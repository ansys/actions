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

"""Integration tests for hk-autorelease git orchestration, using real temp git repos."""

from pathlib import Path
import subprocess
from typing import NamedTuple

import autorelease
from autorelease import (
    AutoReleaseError,
    cherry_pick_commits_into_release,
    main,
    merge_main_into_release,
    read_version,
    run_minor_major_release,
    run_patch_cherry_pick_release,
    run_patch_release,
    towncrier_fragment_paths,
    write_version,
)
import pytest
import tomlkit

# Starting content for each version-source kind, seeded with version "0.2.dev0".
VERSION_SOURCE_CASES = {
    "file": ("VERSION", "0.2.dev0\n"),
    "pyproject": ("pyproject.toml", '[project]\nname = "demo"\nversion = "0.2.dev0"\n'),
    "setup-py": (
        "setup.py",
        "from setuptools import setup\n\nsetup(\n    name='demo',\n    version='0.2.dev0',\n)\n",
    ),
    "python-module": ("_version.py", '__version__ = "0.2.dev0"\n'),
}


class GitRepo(NamedTuple):
    """A working-tree git repo plus the version-source config used to seed it."""

    path: Path
    version_source: str
    version_location: str


def _run(*args, cwd):
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return result.stdout.strip()


def _fake_create_dev_version_bump_pr(calls):
    """Return a stand-in for create_dev_version_bump_pr that records its call args."""

    def _fake(main_branch, bump_branch, release_version, dev_version):
        calls.append((main_branch, bump_branch, release_version, dev_version))
        return "https://example.invalid/pr/1"

    return _fake


def _fake_update_lock_file(calls, lock_file_name="fake.lock", content="fake-lock-content\n"):
    """Return a stand-in for update_lock_file that records its arg and writes a fake lock file."""

    def _fake(lock_file_tool, version_location):
        calls.append(lock_file_tool)
        Path(lock_file_name).write_text(content)
        return lock_file_name

    return _fake


@pytest.fixture(params=sorted(VERSION_SOURCE_CASES))
def git_repo(tmp_path, monkeypatch, request):
    """Create a bare 'origin' repo and a clone with an initial version on main.

    Parametrized across all four ``version-source`` kinds, so every test using
    this fixture runs once per kind.
    """
    version_source = request.param
    version_location, initial_content = VERSION_SOURCE_CASES[version_source]

    origin = tmp_path / "origin.git"
    work = tmp_path / "work"
    _run("init", "--bare", "--initial-branch=main", str(origin), cwd=tmp_path)
    _run("clone", str(origin), str(work), cwd=tmp_path)
    _run("config", "user.email", "bot@example.com", cwd=work)
    _run("config", "user.name", "bot", cwd=work)

    (work / version_location).write_text(initial_content)
    _run("add", version_location, cwd=work)
    _run("commit", "-m", "chore: initial version", cwd=work)
    _run("push", "origin", "main", cwd=work)

    monkeypatch.chdir(work)
    return GitRepo(path=work, version_source=version_source, version_location=version_location)


@pytest.mark.parametrize("release_type", ["minor", "major", "patch", "patch-cherry-pick"])
def test_main_logs_release_progress(git_repo, monkeypatch, capsys, tmp_path, release_type):
    """Every release path reports its progress while preserving action outputs."""
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr([])
    )
    if release_type.startswith("patch"):
        run_minor_major_release(
            "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
        )
        _run("checkout", "main", cwd=git_repo.path)
        (git_repo.path / "fix.txt").write_text("fix\n")
        _run("add", "fix.txt", cwd=git_repo.path)
        _run("commit", "-m", "fix: example", cwd=git_repo.path)
        commit = _run("rev-parse", "HEAD", cwd=git_repo.path)
        _run("push", "origin", "main", cwd=git_repo.path)
        monkeypatch.setenv("CHERRY_PICK_COMMITS", commit)
    capsys.readouterr()
    output_file = tmp_path / "outputs"
    for name, value in {
        "RELEASE_TYPE": release_type,
        "VERSION_SOURCE": git_repo.version_source,
        "VERSION_LOCATION": git_repo.version_location,
        "MAIN_BRANCH": "main",
        "RELEASE_BRANCH_PREFIX": "release/",
        "LOCK_FILE_TOOL": "none",
        "GITHUB_OUTPUT": str(output_file),
        "GH_TOKEN": "secret-must-not-be-logged",  # nosec B105
    }.items():
        monkeypatch.setenv(name, value)

    main()

    version = {"minor": "0.2.0", "major": "1.0.0"}.get(release_type, "0.2.1")
    branch = "release/1.0" if release_type == "major" else "release/0.2"
    output = capsys.readouterr().out
    assert f"[hk-autorelease] Starting {release_type} release" in output
    assert "Synchronizing main branch 'main'" in output
    assert git_repo.version_location in output
    assert f"Pushing release branch '{branch}'" in output
    assert f"Pushing tag 'v{version}'" in output
    assert f"Release complete: v{version}" in output
    if release_type == "patch":
        assert "Merging 'main' into the release branch" in output
    elif release_type == "patch-cherry-pick":
        assert f"Cherry-picking commit '{commit}'" in output
    else:
        assert "Creating draft development-version pull request" in output
        assert "https://example.invalid/pr/1" in output
    assert "secret-must-not-be-logged" not in output
    assert f"new-version={version}\n" in output_file.read_text()
    assert f"release-branch={branch}\n" in output_file.read_text()


def test_run_minor_major_release_minor(git_repo, monkeypatch):
    """Test a minor release: tags the release branch, opens a draft dev-version-bump PR."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )

    release_version, dev_version, branch, pr_url = run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )

    assert release_version == "0.2.0"
    assert dev_version == "0.3.dev0"
    assert branch == "release/0.2"
    assert pr_url == "https://example.invalid/pr/1"
    assert calls == [("main", "chore/bump-dev-version-v0.3.dev0", "0.2.0", "0.3.dev0")]

    _run("tag", "--list", "v0.2.0", cwd=git_repo.path)
    assert _run("tag", "--list", "v0.2.0", cwd=git_repo.path) == "v0.2.0"

    # main itself must be untouched: still the original dev version.
    _run("checkout", "main", cwd=git_repo.path)
    assert read_version(git_repo.version_source, git_repo.version_location) == "0.2.dev0"

    # the bump branch carries the new dev version.
    _run("checkout", "chore/bump-dev-version-v0.3.dev0", cwd=git_repo.path)
    assert read_version(git_repo.version_source, git_repo.version_location) == "0.3.dev0"

    _run("checkout", branch, cwd=git_repo.path)
    assert read_version(git_repo.version_source, git_repo.version_location) == "0.2.0"


def test_run_minor_major_release_rejects_non_dev_version(git_repo, monkeypatch):
    """Test that a minor/major release refuses to run if main doesn't hold a dev version."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    write_version(git_repo.version_source, git_repo.version_location, "0.2.0")
    _run("commit", "-am", "chore: not a dev version", cwd=git_repo.path)
    _run("push", "origin", "main", cwd=git_repo.path)

    with pytest.raises(AutoReleaseError, match="Expected a development version"):
        run_minor_major_release(
            "minor",
            git_repo.version_source,
            git_repo.version_location,
            "main",
            "release/",
            "none",
        )

    assert calls == []


def test_run_minor_major_release_rejects_if_release_branch_already_exists(git_repo, monkeypatch):
    """Test that a minor/major release refuses to run if the release branch already exists."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    _run("checkout", "-b", "release/0.2", cwd=git_repo.path)
    _run("push", "origin", "release/0.2", cwd=git_repo.path)
    _run("checkout", "main", cwd=git_repo.path)
    # Delete the local branch so only 'origin' carries the leftover ref, as it would after a
    # partially-failed run on a fresh checkout -- otherwise git's own local-branch-exists error
    # would mask whether the new pre-flight guard actually fired.
    _run("branch", "-D", "release/0.2", cwd=git_repo.path)
    remote_ref_before = _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path)

    with pytest.raises(AutoReleaseError, match="already exist"):
        run_minor_major_release(
            "minor",
            git_repo.version_source,
            git_repo.version_location,
            "main",
            "release/",
            "none",
        )

    assert calls == []
    # main must be untouched.
    assert read_version(git_repo.version_source, git_repo.version_location) == "0.2.dev0"
    # the release branch on origin must be unchanged (never re-pushed with a new commit).
    assert (
        _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path)
        == remote_ref_before
    )


def test_run_minor_major_release_rejects_if_tag_already_exists(git_repo, monkeypatch):
    """Test that a minor/major release refuses to run if the release tag already exists."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    _run("tag", "v0.2.0", cwd=git_repo.path)
    _run("push", "origin", "v0.2.0", cwd=git_repo.path)
    # Delete the local tag so only 'origin' carries the leftover ref (see comment in the
    # release-branch variant of this test, above).
    _run("tag", "-d", "v0.2.0", cwd=git_repo.path)

    with pytest.raises(AutoReleaseError, match="already exist"):
        run_minor_major_release(
            "minor",
            git_repo.version_source,
            git_repo.version_location,
            "main",
            "release/",
            "none",
        )

    assert calls == []
    # the release branch must never have been pushed.
    assert _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path) == ""


def test_run_patch_release_clean_merge(git_repo, monkeypatch):
    """Test a patch release that merges cleanly into the existing release branch."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )

    release_version, branch = run_patch_release(
        git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )

    assert release_version == "0.2.1"
    assert branch == "release/0.2"
    assert _run("tag", "--list", "v0.2.1", cwd=git_repo.path) == "v0.2.1"
    _run("checkout", branch, cwd=git_repo.path)
    assert read_version(git_repo.version_source, git_repo.version_location) == "0.2.1"


def test_run_patch_release_auto_resolves_version_conflict(git_repo, monkeypatch):
    """A patch merge keeps the release branch's version on conflict."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )

    # Diverge main's version further so merging it would otherwise conflict.
    _run("checkout", "main", cwd=git_repo.path)
    write_version(git_repo.version_source, git_repo.version_location, "0.3.dev1")
    _run("commit", "-am", "chore: tweak dev version", cwd=git_repo.path)
    _run("push", "origin", "main", cwd=git_repo.path)

    release_version, branch = run_patch_release(
        git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )
    assert release_version == "0.2.1"
    _run("checkout", branch, cwd=git_repo.path)
    assert read_version(git_repo.version_source, git_repo.version_location) == "0.2.1"
    assert _run("status", "--porcelain", cwd=git_repo.path) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
@pytest.mark.parametrize("config_file", ["pyproject.toml", "towncrier.toml"])
def test_merge_keeps_main_renamed_fragment_after_release_deletes_it(git_repo, config_file):
    """A rename/delete conflict keeps the renamed fragment from main."""
    root = git_repo.path
    fragments = root / "notes" / "fragments"
    fragments.mkdir(parents=True)
    (root / config_file).write_text(
        '[tool.towncrier]\ndirectory = "notes/fragments"\n', encoding="utf-8"
    )
    old = fragments / "3234.bugfix.md"
    old.write_text("A dependency update.\n", encoding="utf-8")
    _run("add", ".", cwd=root)
    _run("commit", "-m", "add fragments", cwd=root)
    _run("checkout", "-b", "release/0.2", cwd=root)
    _run("rm", "notes/fragments/3234.bugfix.md", cwd=root)
    _run("commit", "-m", "consume fragment", cwd=root)
    _run("checkout", "main", cwd=root)
    _run("mv", "notes/fragments/3234.bugfix.md", "notes/fragments/3292.bugfix.md", cwd=root)
    _run("commit", "-m", "rename fragment", cwd=root)
    _run("checkout", "release/0.2", cwd=root)

    merge_main_into_release("main", "VERSION")

    assert (fragments / "3292.bugfix.md").read_text(encoding="utf-8") == "A dependency update.\n"
    assert not old.exists()
    assert _run("status", "--porcelain", cwd=root) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
def test_run_patch_release_with_renamed_fragment_conflict(git_repo, monkeypatch):
    """A patch release publishes the main-side fragment after a rename/delete conflict."""
    root = git_repo.path
    fragments = root / "doc" / "changelog.d"
    fragments.mkdir(parents=True)
    (root / "towncrier.toml").write_text(
        '[tool.towncrier]\ndirectory = "doc/changelog.d"\n'
        '[[tool.towncrier.type]]\ndirectory = "dependencies"\nname = "Dependencies"\n',
        encoding="utf-8",
    )
    (fragments / "3234.dependencies.md").write_text("Dependency update.\n", encoding="utf-8")
    _run("add", ".", cwd=root)
    _run("commit", "-m", "add fragment", cwd=root)
    _run("push", "origin", "main", cwd=root)
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr([])
    )
    run_minor_major_release("minor", "file", "VERSION", "main", "release/", "none")
    _run("checkout", "release/0.2", cwd=root)
    _run("rm", "doc/changelog.d/3234.dependencies.md", cwd=root)
    _run("commit", "-m", "consume fragment", cwd=root)
    _run("push", "origin", "release/0.2", cwd=root)
    _run("checkout", "main", cwd=root)
    _run(
        "mv",
        "doc/changelog.d/3234.dependencies.md",
        "doc/changelog.d/3292.dependencies.md",
        cwd=root,
    )
    _run("commit", "-m", "rename fragment", cwd=root)
    _run("push", "origin", "main", cwd=root)

    version, branch = run_patch_release("file", "VERSION", "main", "release/", "none")

    assert (version, branch) == ("0.2.1", "release/0.2")
    assert _run("show", "origin/release/0.2:doc/changelog.d/3292.dependencies.md", cwd=root) == (
        "Dependency update."
    )
    assert _run("ls-remote", "--tags", "origin", "refs/tags/v0.2.1", cwd=root)


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
@pytest.mark.parametrize("main_deletes", [False, True])
@pytest.mark.parametrize("custom_type", [False, True])
@pytest.mark.parametrize("issue", ["42", "42[1]"])
def test_merge_accepts_main_fragment_content_or_deletion(
    git_repo, main_deletes, custom_type, issue
):
    """Main wins for both content and modify/delete conflicts."""
    root = git_repo.path
    fragments = root / "changes"
    fragments.mkdir()
    config = '[tool.towncrier]\ndirectory = "changes"\n'
    if custom_type:
        config += '[[tool.towncrier.type]]\ndirectory = "dependencies"\nname = "Dependencies"\n'
    (root / "pyproject.toml").write_text(config, encoding="utf-8")
    fragment = fragments / f"{issue}.{'dependencies' if custom_type else 'bugfix'}.md"
    fragment.write_text("original\n", encoding="utf-8")
    _run("add", ".", cwd=root)
    _run("commit", "-m", "add fragment", cwd=root)
    _run("checkout", "-b", "release/0.2", cwd=root)
    fragment.write_text("release\n", encoding="utf-8")
    _run("commit", "-am", "release changes", cwd=root)
    _run("checkout", "main", cwd=root)
    if main_deletes:
        _run("--literal-pathspecs", "rm", str(fragment.relative_to(root)), cwd=root)
    else:
        fragment.write_text("main\n", encoding="utf-8")
    _run("commit", "-am", "main changes", cwd=root)
    _run("checkout", "release/0.2", cwd=root)

    merge_main_into_release("main", "VERSION")

    if main_deletes:
        assert not fragment.exists()
    else:
        assert fragment.read_text(encoding="utf-8") == "main\n"
    assert _run("status", "--porcelain", cwd=root) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
@pytest.mark.parametrize("configured", [False, True])
def test_merge_aborts_on_nonfragment_conflict(git_repo, configured):
    """No config or a non-fragment inside the configured directory must not be auto-resolved."""
    root = git_repo.path
    (root / "changes").mkdir()
    if configured:
        (root / "pyproject.toml").write_text(
            '[tool.towncrier]\ndirectory = "changes"\n', encoding="utf-8"
        )
    target = root / "changes" / ("README.md" if configured else "42.bugfix.md")
    target.write_text("base\n", encoding="utf-8")
    _run("add", ".", cwd=root)
    _run("commit", "-m", "base", cwd=root)
    _run("checkout", "-b", "release/0.2", cwd=root)
    target.write_text("release\n", encoding="utf-8")
    _run("commit", "-am", "release", cwd=root)
    _run("checkout", "main", cwd=root)
    target.write_text("main\n", encoding="utf-8")
    _run("commit", "-am", "main", cwd=root)
    _run("checkout", "release/0.2", cwd=root)

    with pytest.raises(AutoReleaseError, match="Merge conflicts detected"):
        merge_main_into_release("main", "VERSION")
    assert target.read_text(encoding="utf-8") == "release\n"
    assert _run("status", "--porcelain", cwd=root) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
@pytest.mark.parametrize("unrelated", [False, True])
def test_merge_handles_fragment_version_and_lock_conflicts(git_repo, unrelated):
    """Resolve all supported conflicts together, but abort if another file also conflicts."""
    root = git_repo.path
    (root / "changes").mkdir()
    (root / "pyproject.toml").write_text(
        '[tool.towncrier]\ndirectory = "changes"\n', encoding="utf-8"
    )
    fragment = root / "changes" / "42.bugfix.md"
    lock = root / "uv.lock"
    version = root / "VERSION"
    paths = [fragment, lock, version]
    if unrelated:
        paths.append(root / "README.md")
    for path in paths:
        path.write_text("base\n", encoding="utf-8")
    _run("add", ".", cwd=root)
    _run("commit", "-m", "base", cwd=root)
    _run("checkout", "-b", "release/0.2", cwd=root)
    for path in paths:
        path.write_text("release\n", encoding="utf-8")
    _run("commit", "-am", "release", cwd=root)
    _run("checkout", "main", cwd=root)
    for path in paths:
        path.write_text("main\n", encoding="utf-8")
    _run("commit", "-am", "main", cwd=root)
    _run("checkout", "release/0.2", cwd=root)

    if unrelated:
        with pytest.raises(AutoReleaseError, match="Merge conflicts detected"):
            merge_main_into_release("main", "VERSION")
        assert fragment.read_text(encoding="utf-8") == "release\n"
    else:
        merge_main_into_release("main", "VERSION")
        assert fragment.read_text(encoding="utf-8") == "main\n"
    assert lock.read_text(encoding="utf-8") == "release\n"
    assert version.read_text(encoding="utf-8") == "release\n"
    assert _run("status", "--porcelain", cwd=root) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
def test_merge_uses_main_configuration_and_section(git_repo):
    """Configuration added on main and custom fragment sections are honored."""
    root = git_repo.path
    fragment = root / "notes" / "api" / "42.dependencies.md"
    fragment.parent.mkdir(parents=True)
    fragment.write_text("base\n", encoding="utf-8")
    _run("add", ".", cwd=root)
    _run("commit", "-m", "base", cwd=root)
    _run("checkout", "-b", "release/0.2", cwd=root)
    fragment.write_text("release\n", encoding="utf-8")
    _run("commit", "-am", "release", cwd=root)
    _run("checkout", "main", cwd=root)
    fragment.write_text("main\n", encoding="utf-8")
    (root / "towncrier.toml").write_text(
        '[tool.towncrier]\ndirectory = "notes"\n'
        '[[tool.towncrier.section]]\nname = "API"\npath = "api"\n'
        "[tool.towncrier.fragment.dependencies]\n",
        encoding="utf-8",
    )
    _run("add", ".", cwd=root)
    _run("commit", "-m", "main", cwd=root)
    _run("checkout", "release/0.2", cwd=root)

    merge_main_into_release("main", "VERSION")

    assert fragment.read_text(encoding="utf-8") == "main\n"
    assert _run("status", "--porcelain", cwd=root) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
@pytest.mark.parametrize("path", ["changes/uv.lock", "changes/42.bugfix.md"])
def test_merge_resolves_fragment_shaped_lock_or_version_file_using_release(git_repo, path):
    """Version and lock files take precedence over fragment-shaped filenames."""
    root = git_repo.path
    (root / "changes").mkdir()
    (root / "towncrier.toml").write_text(
        '[tool.towncrier]\ndirectory = "changes"\n'
        "[tool.towncrier.fragment.lock]\n[tool.towncrier.fragment.bugfix]\n",
        encoding="utf-8",
    )
    target = root / path
    target.write_text("base\n", encoding="utf-8")
    _run("add", ".", cwd=root)
    _run("commit", "-m", "base", cwd=root)
    _run("checkout", "-b", "release/0.2", cwd=root)
    target.write_text("release\n", encoding="utf-8")
    _run("commit", "-am", "release", cwd=root)
    _run("checkout", "main", cwd=root)
    target.write_text("main\n", encoding="utf-8")
    _run("commit", "-am", "main", cwd=root)
    _run("checkout", "release/0.2", cwd=root)

    version_location = "./changes/42.bugfix.md" if path.endswith("bugfix.md") else "VERSION"
    merge_main_into_release("main", version_location)
    assert target.read_text(encoding="utf-8") == "release\n"


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
def test_towncrier_fragment_paths_excludes_ignored_files_and_templates(git_repo):
    """Files ignored by Towncrier are never considered auto-resolvable fragments."""
    root = git_repo.path
    (root / "towncrier.toml").write_text(
        '[tool.towncrier]\ndirectory = "changes"\n'
        'ignore = ["ignored.*"]\ntemplate = "changes/template.bugfix.md"\n',
        encoding="utf-8",
    )
    _run("add", "towncrier.toml", cwd=root)
    _run("commit", "-m", "configure towncrier", cwd=root)

    paths = [
        "changes/42.bugfix.md",
        "changes/ignored.bugfix.md",
        "changes/template.bugfix.md",
        "changes/README.md",
        "changes/subdir/43.bugfix.md",
    ]
    assert towncrier_fragment_paths("main", paths) == {"changes/42.bugfix.md"}


def test_run_patch_release_aborts_on_unrelated_conflict(git_repo, monkeypatch):
    """Test that a patch release aborts the merge when an unrelated file conflicts."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )

    _run("checkout", "release/0.2", cwd=git_repo.path)
    (git_repo.path / "README.md").write_text("release branch content\n")
    _run("add", "README.md", cwd=git_repo.path)
    _run("commit", "-m", "docs: release branch readme", cwd=git_repo.path)
    _run("push", "origin", "release/0.2", cwd=git_repo.path)

    _run("checkout", "main", cwd=git_repo.path)
    (git_repo.path / "README.md").write_text("main branch content\n")
    _run("add", "README.md", cwd=git_repo.path)
    _run("commit", "-m", "docs: main readme", cwd=git_repo.path)
    _run("push", "origin", "main", cwd=git_repo.path)

    with pytest.raises(AutoReleaseError, match="Merge conflicts detected") as exc_info:
        run_patch_release(
            git_repo.version_source, git_repo.version_location, "main", "release/", "none"
        )

    # These can only be present because of the appended `git merge` stdout/stderr:
    # "git merge output:" is our literal label, and "CONFLICT (" is text git itself
    # emits on stdout when a merge conflict occurs.
    message = str(exc_info.value)
    assert "git merge output:" in message
    assert "CONFLICT (" in message

    # The merge must have been aborted, leaving a clean working tree.
    assert _run("status", "--porcelain", cwd=git_repo.path) == ""


def test_run_patch_cherry_pick_release_only_picks_listed_commits(git_repo, monkeypatch):
    """Test that patch-cherry-pick only brings in the listed commits, not all of main."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )

    _run("checkout", "main", cwd=git_repo.path)
    (git_repo.path / "a.txt").write_text("a\n")
    _run("add", "a.txt", cwd=git_repo.path)
    _run("commit", "-m", "feat: add a", cwd=git_repo.path)
    commit_a = _run("rev-parse", "HEAD", cwd=git_repo.path)

    (git_repo.path / "b.txt").write_text("b\n")
    _run("add", "b.txt", cwd=git_repo.path)
    _run("commit", "-m", "feat: add b (should NOT be cherry-picked)", cwd=git_repo.path)

    (git_repo.path / "c.txt").write_text("c\n")
    _run("add", "c.txt", cwd=git_repo.path)
    _run("commit", "-m", "feat: add c", cwd=git_repo.path)
    commit_c = _run("rev-parse", "HEAD", cwd=git_repo.path)
    _run("push", "origin", "main", cwd=git_repo.path)

    release_version, branch = run_patch_cherry_pick_release(
        git_repo.version_source,
        git_repo.version_location,
        "main",
        "release/",
        "none",
        [commit_a, commit_c],
    )

    assert release_version == "0.2.1"
    _run("checkout", branch, cwd=git_repo.path)
    assert (git_repo.path / "a.txt").exists()
    assert not (git_repo.path / "b.txt").exists()
    assert (git_repo.path / "c.txt").exists()
    assert read_version(git_repo.version_source, git_repo.version_location) == "0.2.1"


def test_run_patch_cherry_pick_release_aborts_on_unrelated_conflict(git_repo, monkeypatch):
    """Test that patch-cherry-pick aborts the cherry-pick when an unrelated file conflicts."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )

    _run("checkout", "release/0.2", cwd=git_repo.path)
    (git_repo.path / "README.md").write_text("release branch content\n")
    _run("add", "README.md", cwd=git_repo.path)
    _run("commit", "-m", "docs: release branch readme", cwd=git_repo.path)
    _run("push", "origin", "release/0.2", cwd=git_repo.path)

    _run("checkout", "main", cwd=git_repo.path)
    (git_repo.path / "README.md").write_text("main branch content\n")
    _run("add", "README.md", cwd=git_repo.path)
    _run("commit", "-m", "docs: main readme", cwd=git_repo.path)
    commit = _run("rev-parse", "HEAD", cwd=git_repo.path)
    _run("push", "origin", "main", cwd=git_repo.path)

    with pytest.raises(AutoReleaseError, match="produced conflicts"):
        run_patch_cherry_pick_release(
            git_repo.version_source,
            git_repo.version_location,
            "main",
            "release/",
            "none",
            [commit],
        )

    assert _run("status", "--porcelain", cwd=git_repo.path) == ""


def test_run_patch_release_rejects_if_tag_already_exists(git_repo, monkeypatch):
    """Test that a (merge-all) patch release refuses to run if the release tag already exists."""
    calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(calls)
    )
    run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )
    _run("tag", "v0.2.1", cwd=git_repo.path)
    _run("push", "origin", "v0.2.1", cwd=git_repo.path)
    # Delete the local tag so only 'origin' carries the leftover ref (see comment in the
    # release-branch variant of this test, above) -- otherwise the plain `git tag` command
    # inside run_patch_release would itself fail locally with its own "already exists"
    # message, which would also match this test's pattern and mask whether
    # require_refs_available actually ran.
    _run("tag", "-d", "v0.2.1", cwd=git_repo.path)

    with pytest.raises(AutoReleaseError, match="already exist"):
        run_patch_release(
            git_repo.version_source, git_repo.version_location, "main", "release/", "none"
        )

    # The release branch must never have received the bump commit/push.
    _run("checkout", "release/0.2", cwd=git_repo.path)
    assert read_version(git_repo.version_source, git_repo.version_location) == "0.2.0"


def test_run_minor_major_release_regenerates_lock_file(git_repo, monkeypatch):
    """Test that a minor/major release regenerates and commits the lock file on both bumps."""
    pr_calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(pr_calls)
    )
    lock_calls = []
    monkeypatch.setattr("autorelease.update_lock_file", _fake_update_lock_file(lock_calls))

    release_version, dev_version, branch, pr_url = run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "uv"
    )

    # update_lock_file must be called once for the release-branch bump, once for the
    # main-branch dev-version bump.
    assert lock_calls == ["uv", "uv"]

    _run("checkout", branch, cwd=git_repo.path)
    assert _run("ls-files", "fake.lock", cwd=git_repo.path) == "fake.lock"
    assert (git_repo.path / "fake.lock").read_text() == "fake-lock-content\n"

    _run("checkout", "chore/bump-dev-version-v0.3.dev0", cwd=git_repo.path)
    assert _run("ls-files", "fake.lock", cwd=git_repo.path) == "fake.lock"
    assert (git_repo.path / "fake.lock").read_text() == "fake-lock-content\n"


def test_run_patch_release_regenerates_lock_file(git_repo, monkeypatch):
    """Test that a patch release regenerates and commits the lock file."""
    pr_calls = []
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr(pr_calls)
    )
    lock_calls = []
    monkeypatch.setattr("autorelease.update_lock_file", _fake_update_lock_file(lock_calls))
    run_minor_major_release(
        "minor", git_repo.version_source, git_repo.version_location, "main", "release/", "none"
    )
    lock_calls.clear()

    release_version, branch = run_patch_release(
        git_repo.version_source, git_repo.version_location, "main", "release/", "poetry"
    )

    assert lock_calls == ["poetry"]
    _run("checkout", branch, cwd=git_repo.path)
    assert _run("ls-files", "fake.lock", cwd=git_repo.path) == "fake.lock"
    assert (git_repo.path / "fake.lock").read_text() == "fake-lock-content\n"


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
def test_run_minor_major_release_rolls_back_when_pr_creation_fails(git_repo, monkeypatch):
    """A PR creation failure must undo both pushed branches and the local release tag."""

    def _fail_create_pr(*args):
        raise AutoReleaseError("gh pr create failed")

    monkeypatch.setattr("autorelease.create_dev_version_bump_pr", _fail_create_pr)

    with pytest.raises(AutoReleaseError, match="gh pr create failed") as exc_info:
        run_minor_major_release("minor", "file", "VERSION", "main", "release/", "none")

    message = str(exc_info.value)
    assert "rolled back: delete branch 'chore/bump-dev-version-v0.3.dev0'" in message
    assert "rolled back: delete branch 'release/0.2'" in message
    assert _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path) == ""
    assert (
        _run(
            "ls-remote",
            "origin",
            "refs/heads/chore/bump-dev-version-v0.3.dev0",
            cwd=git_repo.path,
        )
        == ""
    )
    assert _run("ls-remote", "origin", "refs/tags/v0.2.0", cwd=git_repo.path) == ""
    assert _run("tag", "--list", "v0.2.0", cwd=git_repo.path) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
def test_run_patch_release_rolls_back_after_tag_push(git_repo, monkeypatch):
    """A failure after a successful tag push restores only refs created by this run."""
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr([])
    )
    run_minor_major_release("minor", "file", "VERSION", "main", "release/", "none")
    previous_branch = _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path)
    previous_tag = _run("ls-remote", "origin", "refs/tags/v0.2.0", cwd=git_repo.path)
    push_tag = autorelease.ReleaseJournal.push_tag

    def _push_tag_then_fail(self, tag):
        push_tag(self, tag)
        raise AutoReleaseError("failure after tag push")

    monkeypatch.setattr("autorelease.ReleaseJournal.push_tag", _push_tag_then_fail)

    with pytest.raises(AutoReleaseError, match="failure after tag push") as exc_info:
        run_patch_release("file", "VERSION", "main", "release/", "none")

    assert "rolled back: reset branch 'release/0.2'" in str(exc_info.value)
    assert _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path) == (
        previous_branch
    )
    assert _run("ls-remote", "origin", "refs/tags/v0.2.0", cwd=git_repo.path) == previous_tag
    assert _run("ls-remote", "origin", "refs/tags/v0.2.1", cwd=git_repo.path) == ""
    assert _run("tag", "--list", "v0.2.1", cwd=git_repo.path) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
def test_run_minor_major_release_rolls_back_push_with_ambiguous_result(git_repo, monkeypatch):
    """Test that a push accepted remotely before a client error is still rolled back."""
    run_git = autorelease.run_git
    push_reported_failure = False

    def _push_then_fail(*args, **kwargs):
        nonlocal push_reported_failure
        result = run_git(*args, **kwargs)
        if (
            not push_reported_failure
            and args[0] == "push"
            and (args[-1] == "release/0.2" or args[-1].endswith("refs/heads/release/0.2"))
        ):
            push_reported_failure = True
            raise AutoReleaseError("connection lost after push")
        return result

    monkeypatch.setattr("autorelease.run_git", _push_then_fail)

    with pytest.raises(AutoReleaseError, match="connection lost after push") as exc_info:
        run_minor_major_release("minor", "file", "VERSION", "main", "release/", "none")

    assert "rolled back: delete branch 'release/0.2'" in str(exc_info.value)
    assert _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path) == ""
    assert _run("ls-remote", "origin", "refs/tags/v0.2.0", cwd=git_repo.path) == ""
    assert _run("tag", "--list", "v0.2.0", cwd=git_repo.path) == ""


@pytest.mark.parametrize("git_repo", ["file"], indirect=True)
def test_run_patch_release_does_not_delete_tag_changed_after_push(git_repo, monkeypatch, tmp_path):
    """Test rollback preserves a tag ref that another actor changed after this run pushed it."""
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr([])
    )
    run_minor_major_release("minor", "file", "VERSION", "main", "release/", "none")
    before = _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path)
    remote = tmp_path / "origin.git"
    push_tag = autorelease.ReleaseJournal.push_tag
    changed_sha = _run("rev-parse", "refs/heads/main", cwd=git_repo.path)
    previous_tag = _run("ls-remote", "origin", "refs/tags/v0.2.0", cwd=git_repo.path)

    def _push_then_change_tag(self, tag):
        push_tag(self, tag)
        _run(
            "--git-dir",
            str(remote),
            "update-ref",
            f"refs/tags/{tag}",
            changed_sha,
            cwd=git_repo.path,
        )
        raise AutoReleaseError("failure after tag push")

    monkeypatch.setattr("autorelease.ReleaseJournal.push_tag", _push_then_change_tag)

    with pytest.raises(AutoReleaseError, match="failure after tag push") as exc_info:
        run_patch_release("file", "VERSION", "main", "release/", "none")

    assert "FAILED to delete tag 'v0.2.1'" in str(exc_info.value)
    assert _run("ls-remote", "origin", "refs/heads/release/0.2", cwd=git_repo.path) == before
    assert _run("ls-remote", "origin", "refs/tags/v0.2.0", cwd=git_repo.path) == previous_tag
    assert _run("ls-remote", "origin", "refs/tags/v0.2.1", cwd=git_repo.path).split("\t")[0] == (
        changed_sha
    )
    assert _run("tag", "--list", "v0.2.1", cwd=git_repo.path) == ""


def _fake_uv_lock(lock_file_tool, version_location):
    """Stand-in for update_lock_file that writes a uv.lock embedding the project's version."""
    project = tomlkit.parse(Path(version_location).read_text())["project"]
    Path("uv.lock").write_text(
        f'version = "{project["version"]}"\n'
        "# separates the version and dependencies hunks\n"
        f'dependencies = "{",".join(project["dependencies"])}"\n'
    )
    return "uv.lock"


def _setup_uv_project_with_diverged_main(git_repo, monkeypatch):
    """Cut release/0.2, then land the dev-version bump and a new dependency on main.

    Returns the ``(dev_bump_commit, dependency_commit)`` SHAs on main.
    """
    monkeypatch.setattr(
        "autorelease.create_dev_version_bump_pr", _fake_create_dev_version_bump_pr([])
    )
    monkeypatch.setattr("autorelease.update_lock_file", _fake_uv_lock)

    pyproject = git_repo.path / "pyproject.toml"
    pyproject.write_text(
        '[project]\nname = "demo"\nversion = "0.2.dev0"\ndescription = "demo"\ndependencies = []\n'
    )
    _fake_uv_lock("uv", "pyproject.toml")
    _run("add", "pyproject.toml", "uv.lock", cwd=git_repo.path)
    _run("commit", "-m", "chore: add uv.lock", cwd=git_repo.path)
    _run("push", "origin", "main", cwd=git_repo.path)

    run_minor_major_release("minor", "pyproject", "pyproject.toml", "main", "release/", "uv")

    _run("checkout", "main", cwd=git_repo.path)
    _run("merge", "--ff-only", "chore/bump-dev-version-v0.3.dev0", cwd=git_repo.path)
    dev_bump_commit = _run("rev-parse", "HEAD", cwd=git_repo.path)
    pyproject.write_text(pyproject.read_text().replace("[]", '["requests"]'))
    _fake_uv_lock("uv", "pyproject.toml")
    _run("commit", "-am", "feat: add requests", cwd=git_repo.path)
    dependency_commit = _run("rev-parse", "HEAD", cwd=git_repo.path)
    _run("push", "origin", "main", cwd=git_repo.path)
    return dev_bump_commit, dependency_commit


def _assert_release_keeps_version_and_gets_dependency(git_repo, branch):
    _run("checkout", branch, cwd=git_repo.path)
    assert read_version("pyproject", "pyproject.toml") == "0.2.1"
    assert '["requests"]' in (git_repo.path / "pyproject.toml").read_text()
    assert (git_repo.path / "uv.lock").read_text() == (
        'version = "0.2.1"\n'
        "# separates the version and dependencies hunks\n"
        'dependencies = "requests"\n'
    )


@pytest.mark.parametrize("git_repo", ["pyproject"], indirect=True)
def test_run_patch_release_auto_resolves_pyproject_and_lock_file_conflict(git_repo, monkeypatch):
    """A patch merge keeps release-side version hunks while retaining other changes."""
    _setup_uv_project_with_diverged_main(git_repo, monkeypatch)

    release_version, branch = run_patch_release(
        "pyproject", "pyproject.toml", "main", "release/", "uv"
    )
    assert release_version == "0.2.1"
    _assert_release_keeps_version_and_gets_dependency(git_repo, branch)


@pytest.mark.parametrize("git_repo", ["pyproject"], indirect=True)
@pytest.mark.parametrize("commit_count", [1, 2])
def test_cherry_pick_skips_commit_emptied_by_conflict_resolution(
    git_repo, monkeypatch, capsys, commit_count
):
    """Skip a version-only pick without losing subsequent non-conflicting changes."""
    commits = _setup_uv_project_with_diverged_main(git_repo, monkeypatch)
    _run("checkout", "release/0.2", cwd=git_repo.path)
    original_head = _run("rev-parse", "HEAD", cwd=git_repo.path)

    cherry_pick_commits_into_release(list(commits[:commit_count]), "pyproject.toml")

    assert read_version("pyproject", "pyproject.toml") == "0.2.0"
    assert not (git_repo.path / ".git" / "CHERRY_PICK_HEAD").exists()
    assert _run("status", "--porcelain", cwd=git_repo.path) == ""
    assert f"Skipping commit '{commits[0]}'" in capsys.readouterr().out
    if commit_count == 1:
        assert _run("rev-parse", "HEAD", cwd=git_repo.path) == original_head
    else:
        assert _run("rev-list", "--count", f"{original_head}..HEAD", cwd=git_repo.path) == "1"
        project = tomlkit.parse((git_repo.path / "pyproject.toml").read_text())["project"]
        assert project["dependencies"] == ["requests"]
        assert 'dependencies = "requests"' in (git_repo.path / "uv.lock").read_text()


@pytest.mark.parametrize("git_repo", ["pyproject"], indirect=True)
def test_run_patch_cherry_pick_release_auto_resolves_pyproject_and_lock_file_conflict(
    git_repo, monkeypatch
):
    """Test that patch-cherry-pick keeps the release side of conflicting pyproject/lock hunks."""
    commits = _setup_uv_project_with_diverged_main(git_repo, monkeypatch)

    release_version, branch = run_patch_cherry_pick_release(
        "pyproject", "pyproject.toml", "main", "release/", "uv", list(commits)
    )

    assert release_version == "0.2.1"
    _assert_release_keeps_version_and_gets_dependency(git_repo, branch)
