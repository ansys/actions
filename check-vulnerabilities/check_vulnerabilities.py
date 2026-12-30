# Copyright (C) 2022 - 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""
Security vulnerabilities script.

Notes
-----
Script for detecting vulnerabilities on a given repo and creating
associated security vulnerability advisories.

Every parameter is available both as a command line option and as an
environment variable. The only exception is the GitHub token, which is read
exclusively from ``DEPENDENCY_CHECK_TOKEN``.

In addition to Safety and Bandit outputs, this script can optionally parse
``uv audit`` results when ``--uv-audit`` is passed.
"""

import hashlib
import json
import os
from pathlib import Path
import re
import sys
from typing import Any

import click
import github
from github.AdvisoryVulnerability import (
    SimpleAdvisoryVulnerability,
    SimpleAdvisoryVulnerabilityPackage,
)
from requests.exceptions import SSLError

# The token is intentionally not exposed as a command line option for security reasons.
TOKEN = os.environ.get("DEPENDENCY_CHECK_TOKEN", None)

_SSL_CORPORATE_NETWORK_HINT = (
    "On corporate networks, an SSL inspection proxy may intercept HTTPS connections "
    "and present its own certificate, which the requests library does not trust by default "
    "(it uses certifi's CA bundle). To fix this, set REQUESTS_CA_BUNDLE to a combined CA "
    "bundle that includes both the corporate root CA and the standard certifi bundle."
)

_UV_AUDIT_SUMMARY = re.compile(
    r"Found\s+(?:(?P<known_no>no)|(?P<known>\d+))\s+known\s+vulnerabilit(?:y|ies)\s+and\s+"
    r"(?:(?P<adverse_no>no)|(?P<adverse>\d+))\s+adverse\s+project\s+status(?:es)?\s+in\s+"
    r"(?P<packages>\d+)\s+packages?",
    flags=re.IGNORECASE,
)
_UV_AUDIT_DETAILS_MARKER = re.compile(r"(?m)^Vulnerabilities:\s*$")


def dict_hash(dictionary: dict[str, Any]) -> str:
    """MD5 hash of a dictionary.

    Parameters
    ----------
    dictionary : Dict[str, Any]
        Dictionary to hash.

    Returns
    -------
    str
        MD5 hash of the dictionary.
    """
    dhash = hashlib.md5(usedforsecurity=False)
    # We need to sort arguments so {'a': 1, 'b': 2} is
    # the same as {'b': 2, 'a': 1}
    encoded = json.dumps(dictionary, sort_keys=True).encode()
    dhash.update(encoded)
    return dhash.hexdigest()


def parse_uv_audit_log(uv_audit_output: str) -> tuple[int, int, str]:
    """Parse the output of one or more ``uv audit`` runs.

    Parameters
    ----------
    uv_audit_output : str
        Content of ``info_uv_audit.log``.

    Returns
    -------
    tuple[int, int, str]
        Total known vulnerabilities, total adverse project statuses, and
        vulnerability details of all runs.
    """
    summaries = list(_UV_AUDIT_SUMMARY.finditer(uv_audit_output))
    if not summaries:
        raise RuntimeError(
            "Unable to parse uv audit summary from 'info_uv_audit.log'. "
            "Expected line starting with 'Found ... known vulnerabilities and ... "
            "adverse project statuses in ... packages'."
        )

    known_vulnerabilities = sum(int(summary.group("known") or "0") for summary in summaries)
    adverse_project_statuses = sum(int(summary.group("adverse") or "0") for summary in summaries)

    detail_sections = _UV_AUDIT_DETAILS_MARKER.split(uv_audit_output)[1:]
    details = "\n\n".join(_UV_AUDIT_SUMMARY.sub("", section).strip() for section in detail_sections)

    return known_vulnerabilities, adverse_project_statuses, details


def _validate_repository(ctx, param, value: str) -> str:
    """Ensure the repository is given as '<owner>/<repository>'."""
    if not re.fullmatch(r"[^/\s]+/[^/\s]+", value):
        raise click.BadParameter(
            f"Invalid repository '{value}'. Expected format: '<owner>/<repository>'."
        )
    return value


def check_vulnerabilities(
    package: str,
    repository: str,
    dry_run: bool = False,
    create_issues: bool = False,
    uv_audit_enabled: bool = False,
):
    """Check library and third-party vulnerabilities.

    This function consumes ``info_safety.json`` and ``info_bandit.json``.
    When ``uv_audit_enabled`` is set, it also parses ``info_uv_audit.log``
    to include ``uv audit`` findings in the report.

    Parameters
    ----------
    package : str
        Python package name being evaluated, as shown on PyPI.
    repository : str
        Full name of the repository to evaluate, as ``<owner>/<repository>``.
    dry_run : bool, default: False
        Whether to print the detected advisories instead of creating them.
    create_issues : bool, default: False
        Whether to create an issue for each new advisory detected.
    uv_audit_enabled : bool, default: False
        Whether to parse ``info_uv_audit.log`` findings.

    Returns
    -------
    bool
        Whether new advisories have been detected or not.
    """
    new_advisory_detected = False
    uv_audit_vulnerability_details = ""

    if not TOKEN:
        raise RuntimeError("Required environment variable 'DEPENDENCY_CHECK_TOKEN' is not defined.")

    if dry_run:
        print("Dry run... not creating advisories and issues.")
        print("Information will be presented on screen.\n")

    # Load the security checks
    safety_results = {}
    with Path("info_safety.json").open("r") as json_file:
        safety_results = json.loads(json_file.read())

    # If the security checks have not been loaded... problem ahead!
    if not safety_results:
        raise RuntimeError(
            "Safety results have not been generated... Something went wrong during",
            "the execution of 'safety check -o bare --save-json info_safety.json'. ",
            "Verify workflow logs.",
        )

    # Parse uv audit output log when uv audit has been enabled in the action.
    if uv_audit_enabled:
        uv_audit_log_path = Path("info_uv_audit.log")
        if not uv_audit_log_path.exists():
            raise FileNotFoundError("Uv audit was enabled but 'info_uv_audit.log' is missing.")

        uv_audit_output = uv_audit_log_path.read_text(encoding="utf-8", errors="replace")
        (
            uv_audit_known_vulnerabilities,
            uv_audit_adverse_project_statuses,
            uv_audit_vulnerability_details,
        ) = parse_uv_audit_log(uv_audit_output)
        if uv_audit_known_vulnerabilities > 0 or uv_audit_adverse_project_statuses > 0:
            new_advisory_detected = True

    # Connect to the repository
    g = github.Github(auth=github.Auth.Token(TOKEN))

    # Get the repository
    try:
        repo = g.get_repo(repository)
    except SSLError as e:
        raise RuntimeError(
            "SSL error occurred while trying to access the GitHub API. "
            + _SSL_CORPORATE_NETWORK_HINT
            + " Setting it to the corporate CA alone is not sufficient: it replaces "
            + "certifi entirely, causing connections to domains not intercepted by "
            + "the proxy to fail as well."
        ) from e

    # Get the available security advisories
    existing_advisories = {}
    try:
        pl_advisories = repo.get_repository_advisories()
        pl_advisories.totalCount
    except Exception:
        # In case there is trouble accessing the repo
        pl_advisories = []

    for advisory in pl_advisories:
        existing_advisories[advisory.summary] = advisory

    ###############################################################################
    # THIRD PARTY SECURITY ADVISORIES
    ###############################################################################

    # Process the detected advisories by Safety
    safety_results_reported = 0
    vulnerability: dict
    for vulnerability in safety_results["vulnerabilities"]:
        # Retrieve the needed values
        v_id = vulnerability.get("vulnerability_id")
        v_package = vulnerability.get("package_name")
        v_cve = vulnerability.get("CVE")
        v_url = vulnerability.get("more_info_url")
        v_desc = vulnerability.get("advisory")
        v_affected_versions = vulnerability.get("vulnerable_spec")
        v_fixed_versions = vulnerability.get("fixed_versions")

        # Advisory info
        summary = f"Safety vulnerability {v_id} for package '{v_package}'"

        vuln_adv = SimpleAdvisoryVulnerability(
            package=SimpleAdvisoryVulnerabilityPackage(name=f"{v_package}", ecosystem="pip"),
            vulnerable_version_range=f"{v_affected_versions}",
            patched_versions=f"{v_fixed_versions}",
            vulnerable_functions=[],
        )
        desc = f"""
{v_desc}

#### More information

Visit {v_url} to find out more information.
"""
        # Check if the advisory already exists
        if existing_advisories.get(summary):
            continue
        elif not dry_run:
            # New safety advisory detected
            safety_results_reported += 1
            new_advisory_detected = True

            # Create the advisory but do not publish it
            advisory = repo.create_repository_advisory(
                summary=summary,
                description=desc,
                severity_or_cvss_vector_string="medium",
                cve_id=v_cve,
                vulnerabilities=[vuln_adv],
            )

            # Create an issue
            if create_issues:
                issue_body = f"""
A new security advisory was open in this repository. See {advisory.html_url}.

---
**NOTE**

Please update the security advisory status after evaluating. Publish the advisory
once it has been verified (since it has been created in draft mode).

---

#### Description

{desc}
"""
                repo.create_issue(title=summary, body=issue_body, labels=["security"])
        else:
            # New safety advisory detected
            safety_results_reported += 1
            new_advisory_detected = True
            print("===========================================\n")
            print(f"{summary}")
            print(f"{desc}")

    ###############################################################################
    # LIBRARY SECURITY ADVISORIES
    ###############################################################################

    # Load the bandit checks
    bandit_results = {}
    with Path("info_bandit.json").open("r") as json_file:
        bandit_results = json.loads(json_file.read())

    # If the bandit results have not been loaded... problem ahead!
    if not bandit_results:
        raise RuntimeError(
            "Bandit results have not been generated... Something went wrong during",
            "the execution of 'bandit -r <source-directory> -o info_bandit.json -f json'. ",
            "Verify workflow logs.",
        )

    # Process the detected advisories by Bandit
    bandit_results_reported = 0
    vulnerability: dict
    for vulnerability in bandit_results["results"]:
        # Retrieve the needed values
        v_hash = dict_hash(vulnerability)
        v_test_id = vulnerability.get("test_id")
        v_test_name = vulnerability.get("test_name")
        v_severity_level = vulnerability.get("issue_severity", "medium").lower()
        v_filename = vulnerability.get("filename")
        v_code = vulnerability.get("code")
        v_package = package
        v_cwe = vulnerability.get("issue_cwe", {"id": "", "link": ""})
        v_url = vulnerability.get("more_info")
        v_desc = vulnerability.get("issue_text")

        # Advisory info
        summary = f"Bandit [{v_test_id}:{v_test_name}] on {v_filename} - Hash: {v_hash}"
        vuln_adv = SimpleAdvisoryVulnerability(
            package=SimpleAdvisoryVulnerabilityPackage(name=f"{v_package}", ecosystem="pip"),
            vulnerable_functions=[],
            vulnerable_version_range=None,
            patched_versions=None,
        )
        desc = f"""
{v_desc}

#### Code

On file {v_filename}:

```
{v_code}
```

#### CWE - {v_cwe["id"]}

For more information see {v_cwe["link"]}

#### More information

Visit {v_url} to find out more information.
"""
        # Check if the advisory already exists
        if existing_advisories.get(summary):
            continue
        elif not dry_run:
            # New bandit advisory detected
            bandit_results_reported += 1
            new_advisory_detected = True

            # Create the advisory but do not publish it
            advisory = repo.create_repository_advisory(
                summary=summary,
                description=desc,
                severity_or_cvss_vector_string=v_severity_level,
                vulnerabilities=[vuln_adv],
                cwe_ids=[f"CWE-{v_cwe['id']}"],
            )

            # Create an issue
            if create_issues:
                issue_body = f"""
A new security advisory was open in this repository. See {advisory.html_url}.

---
**NOTE**

Please update the security advisory status after evaluating. Publish the advisory
once it has been verified (since it has been created in draft mode).

---

#### Description
{desc}
"""
                repo.create_issue(title=summary, body=issue_body, labels=["security"])
        else:
            # New bandit advisory detected
            bandit_results_reported += 1
            new_advisory_detected = True
            print("===========================================\n")
            print(f"{summary}")
            print(f"{desc}")

    # Print out information
    safety_entries = len(safety_results["vulnerabilities"])
    bandit_entries = len(bandit_results["results"])

    uv_detected_findings = 0
    if uv_audit_enabled:
        uv_detected_findings = uv_audit_known_vulnerabilities + uv_audit_adverse_project_statuses

    total_detected = safety_entries + bandit_entries + uv_detected_findings
    total_reported = safety_results_reported + bandit_results_reported

    print("*****************************************************************************")
    print(f"Total 'safety' advisories detected: {safety_entries}")
    print(f"Total 'safety' advisories reported: {safety_results_reported}")
    if uv_audit_enabled:
        print(f"Total 'uv audit' known vulnerabilities: {uv_audit_known_vulnerabilities}")
        print(f"Total 'uv audit' adverse project statuses: {uv_audit_adverse_project_statuses}")
        print(f"Total 'uv audit' findings detected: {uv_detected_findings}")
    print(f"Total 'bandit' advisories detected: {bandit_entries}")
    print(f"Total 'bandit' advisories reported: {bandit_results_reported}")
    print("*****************************************************************************")
    print(f"Total advisories/findings detected: {total_detected}")
    print(f"Total advisories reported: {total_reported}")
    print("*****************************************************************************")
    if uv_audit_enabled:
        print("Note: 'uv audit' advisories may contain duplicates of 'safety' advisories.")
        if uv_audit_vulnerability_details:
            print("Uv audit vulnerabilities:")
            print(uv_audit_vulnerability_details)
        print("*****************************************************************************")

    # Return whether new advisories have been created or not
    return new_advisory_detected


def generate_advisory_files():
    """
    Generate advisory files for local purposes.

    This function runs ``safety``, ``bandit``, and ``uv audit`` at the current
    location and generates local artifacts consumed by ``check_vulnerabilities``.

    Generated files
    ---------------
    - ``info_safety.json`` from safety
    - ``info_bandit.json`` from bandit
    - ``info_uv_audit.log`` from uv audit

    Prerequisites
    -------------
    - ``requirements-for-safety.txt`` exists in the working directory
    - ``safety``, ``bandit``, and ``uv`` executables are available

    Notes
    -----
    This function should ONLY be used for local purposes.
    """
    import shutil
    import subprocess

    # Delete previous advisory files
    if Path("info_safety.json").exists():
        Path("info_safety.json").unlink()
    if Path("info_bandit.json").exists():
        Path("info_bandit.json").unlink()
    if Path("info_uv_audit.log").exists():
        Path("info_uv_audit.log").unlink()
    safety_exe = shutil.which("safety")
    if safety_exe is None:
        raise FileNotFoundError("safety executable not found")
    bandit_exe = shutil.which("bandit")
    if bandit_exe is None:
        raise FileNotFoundError("bandit executable not found")
    uv_audit_exe = shutil.which("uv")
    if uv_audit_exe is None:
        raise FileNotFoundError("uv executable not found")

    if not Path("requirements-for-safety.txt").exists():
        raise FileNotFoundError(
            "Expected requirements-for-safety.txt not found. "
            "This file is required for running the safety vulnerability check and should "
            "contain the list of dependencies to scan."
        )

    # Safety check - invoke the safety executable directly to avoid Safety reading
    # the parent process argv (a Safety 3.x bug when called via `python -m safety`)
    try:
        result = subprocess.run(
            [
                safety_exe,
                "check",
                "--output",
                "json",
                "--save-json",
                "info_safety.json",
                "--policy-file",
                ".safety-ignore.yml",
                "-r",
                "requirements-for-safety.txt",
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        if any("unable to reach the server" in msg for msg in [result.stdout, result.stderr]):
            raise RuntimeError(
                "Safety could not reach the vulnerability database (pyup.io). "
                + _SSL_CORPORATE_NETWORK_HINT
            )
    except RuntimeError:
        raise
    except Exception as e:
        print(f"Safety check warning: {e}")
    finally:
        print("Safety check performed.")

    # Bandit check - invoke the bandit executable directly
    try:
        subprocess.run(
            [bandit_exe, "-r", "./src", "-o", "info_bandit.json", "-f", "json"],
            check=False,
        )
    except Exception as e:
        print(f"Bandit check warning: {e}")
    finally:
        print("Bandit check performed.")

    # UV audit check - invoke the uv executable directly
    try:
        with Path("info_uv_audit.log").open("w", encoding="utf-8") as uv_audit_log:
            subprocess.run(
                [
                    uv_audit_exe,
                    "audit",
                    "--frozen",
                    "--no-default-groups",
                    "--preview-features",
                    "audit-command",
                ],
                check=False,
                stdout=uv_audit_log,
                stderr=subprocess.STDOUT,
                text=True,
            )
    except Exception as e:
        print(f"Uv audit check warning: {e}")
    finally:
        print("Uv audit check performed.")

    print("Advisory files generated successfully.")


@click.command(short_help="Perform third-party and in-library vulnerability analysis.")
@click.option(
    "--package",
    "-p",
    required=True,
    envvar="DEPENDENCY_CHECK_PACKAGE_NAME",
    help="Python package name being evaluated, as shown on PyPI.",
)
@click.option(
    "--repository",
    "-r",
    required=True,
    envvar="DEPENDENCY_CHECK_REPOSITORY",
    callback=_validate_repository,
    help="Full name of the repository to evaluate, as '<owner>/<repository>'.",
)
@click.option(
    "--dry-run",
    is_flag=True,
    default=False,
    envvar="DEPENDENCY_CHECK_DRY_RUN",
    help="Print the detected advisories on screen instead of creating them.",
)
@click.option(
    "--error-on-new-advisory",
    is_flag=True,
    default=False,
    envvar="DEPENDENCY_CHECK_ERROR_EXIT",
    help="Exit with an error code if a new advisory is detected.",
)
@click.option(
    "--create-issues",
    is_flag=True,
    default=False,
    envvar="DEPENDENCY_CHECK_CREATE_ISSUES",
    help="Create an issue for each new advisory detected.",
)
@click.option(
    "--uv-audit",
    is_flag=True,
    default=False,
    envvar="DEPENDENCY_CHECK_UV_AUDIT_ENABLED",
    help="Include 'uv audit' findings from 'info_uv_audit.log' in the report.",
)
@click.option(
    "--run-local",
    is_flag=True,
    default=False,
    help="Generate the advisory files locally and run in dry run mode.",
)
def main(
    package: str,
    repository: str,
    dry_run: bool,
    error_on_new_advisory: bool,
    create_issues: bool,
    uv_audit: bool,
    run_local: bool,
):
    """Run the main function."""
    if run_local:
        generate_advisory_files()
        dry_run = True

    new_advisory_detected = check_vulnerabilities(
        package=package,
        repository=repository,
        dry_run=dry_run,
        create_issues=create_issues,
        uv_audit_enabled=uv_audit,
    )

    if new_advisory_detected and error_on_new_advisory:
        # New advisories detected - exit with error
        sys.exit(1)
    else:
        # No new advisories detected or no failure requested
        pass


if __name__ == "__main__":
    main()
