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

"""Tests for the uv audit log parser."""

from check_vulnerabilities import parse_uv_audit_log
import pytest

PROJECT_RUN = """\
Found 1 known vulnerability and no adverse project statuses in 1 package

Vulnerabilities:

urllib3 1.26.18 has 1 known vulnerability:

- PYSEC-2026-1995: urllib3 Proxy-Authorization header is not stripped
"""

GROUPS_RUN = """\
Found 2 known vulnerabilities and 1 adverse project status in 3 packages

Vulnerabilities:

jinja2 3.1.4 has 2 known vulnerabilities:

- PYSEC-2026-1472: Jinja has a sandbox breakout through malicious filenames
"""

CLEAN_RUN = "Found no known vulnerabilities and no adverse project statuses in 0 packages\n"


def test_parse_single_run_with_one_package():
    """Test that a summary for one package is parsed."""
    known, adverse, details = parse_uv_audit_log(PROJECT_RUN)

    assert (known, adverse) == (1, 0)
    assert details.startswith("urllib3 1.26.18")


def test_parse_project_and_groups_runs():
    """Test that the findings of all runs are added together."""
    known, adverse, details = parse_uv_audit_log(CLEAN_RUN + PROJECT_RUN + GROUPS_RUN)

    assert (known, adverse) == (3, 1)
    assert "urllib3 1.26.18" in details
    assert "jinja2 3.1.4" in details
    assert "Found" not in details


def test_parse_log_without_summary_raises():
    """Test that a log without a summary raises an error."""
    with pytest.raises(RuntimeError, match="Unable to parse uv audit summary"):
        parse_uv_audit_log("error: Failed to read uv.lock")
