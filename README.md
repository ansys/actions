# Ansys actions

[![ansys][Ansys badge]][actions.docs.ansys.com]
[![CI-CD][CI-CD badge]][CI-CD yml]
[![MIT][MIT badge]][MIT url]

This repository contains GitHub actions. Projects in the Ansys ecosystem use
these actions in their [GitHub workflows].

For more information about the actions and how to use them, see
[actions.docs.ansys.com].

## Recommended workflow strategy

Use the actions in [ansys/actions] together to make a simple and effective
continuous integration and continuous delivery (CI/CD) pipeline. The
recommendations in this section come from the workflows of most PyAnsys
projects.

Most PyAnsys projects have these workflows:

- **CI/CD workflow** (`ci_cd.yml`): Makes sure that the code is correct. Then
  it releases the library and deploys the documentation.
- **Labels workflow** (`label.yml`): Adds labels to pull requests and makes the
  changelog fragments.
- **Nightly workflow** (`nightly.yml`): Tests the library and builds the
  documentation one time each day. This workflow is optional.

### CI/CD workflow

These events start the CI/CD workflow:

- You push a commit to a pull request.
- You merge a pull request into the `main` branch.
- You push a release tag, for example `v1.2.0`.

All the events use the same jobs and the same job dependencies. A condition
(`if:`) on each job selects the jobs that run for each event.

The table shows the action that each job uses and the events that start each
job. A check mark (✅) shows that the job runs for the event. A dash (—) shows
that the job does not run.

| Job               | Action                                             | Pull request | Merge to `main` | Release tag |
|-------------------|----------------------------------------------------|:------------:|:---------------:|:-----------:|
| Actions security  | `check-actions-security`                           | ✅           | ✅              | ✅          |
| Vulnerabilities   | `check-vulnerabilities`                            | ✅           | ✅              | ✅          |
| Code style        | `code-style`                                       | ✅           | ✅              | ✅          |
| Smoke tests       | `build-wheelhouse`                                 | ✅           | ✅              | ✅          |
| Tests             | `tests-pytest` or a job for your project           | ✅           | ✅              | ✅          |
| Doc style         | `doc-style`                                        | ✅           | ✅              | ✅          |
| Doc build         | `doc-build`                                        | ✅           | ✅              | ✅          |
| Build library     | `build-library`                                    | ✅           | ✅              | ✅          |
| Doc deploy dev    | `doc-deploy-dev`                                   | —            | ✅              | —           |
| Update changelog  | `doc-deploy-changelog`                             | —            | —               | ✅          |
| Release library   | `pypa/gh-action-pypi-publish` and `release-github` | —            | —               | ✅          |
| Doc deploy stable | `doc-deploy-stable`                                | —            | —               | ✅          |

The diagrams below show the same data. Each diagram shows the job
dependencies for one event. The jobs with a purple background run. The jobs
with a grey background do not run.

#### When you push a commit to a pull request

This run makes sure that the code and the documentation obey the project
style. It also makes sure that the tests pass and that the project can build
all its artifacts. Two jobs do a security check of the dependencies and of the
workflows.

```mermaid
graph LR
    SEC(Actions security)
    VUL(Vulnerabilities)
    CS(Code style)
    SMK(Smoke tests)
    T(Tests)
    DS(Doc style)
    DB(Doc build)
    CL(Update changelog)
    BL(Build library)
    DEV(Doc deploy dev)
    REL(Release library)
    STB(Doc deploy stable)

    SEC --> BL
    VUL --> BL
    CS --> SMK
    SMK --> T
    T --> BL
    DS --> DB
    DB --> BL
    BL --> DEV
    BL --> REL
    CL -----> REL
    REL --> STB

    classDef run fill:#592c82,stroke:#3c1e59,stroke-width:3px,color:#fff,font-weight:bold
    classDef skip fill:#d3d3d3,stroke:#a9a9a9,stroke-width:2px,color:#000
    linkStyle default stroke:#592c82,stroke-width:2px
    class SEC,VUL,CS,SMK,T,DS,DB,BL run
    class CL,DEV,REL,STB skip
```

#### When you merge a pull request into the main branch

This run does the same checks as the pull request run. The main branch has new
changes, thus the run also deploys the development documentation.

```mermaid
graph LR
    SEC(Actions security)
    VUL(Vulnerabilities)
    CS(Code style)
    SMK(Smoke tests)
    T(Tests)
    DS(Doc style)
    DB(Doc build)
    CL(Update changelog)
    BL(Build library)
    DEV(Doc deploy dev)
    REL(Release library)
    STB(Doc deploy stable)

    SEC --> BL
    VUL --> BL
    CS --> SMK
    SMK --> T
    T --> BL
    DS --> DB
    DB --> BL
    BL --> DEV
    BL --> REL
    CL -----> REL
    REL --> STB

    classDef run fill:#592c82,stroke:#3c1e59,stroke-width:3px,color:#fff,font-weight:bold
    classDef skip fill:#d3d3d3,stroke:#a9a9a9,stroke-width:2px,color:#000
    linkStyle default stroke:#592c82,stroke-width:2px
    class SEC,VUL,CS,SMK,T,DS,DB,BL,DEV run
    class CL,REL,STB skip
```

#### When you push a release tag

This run does the same checks again. Then it publishes the release and deploys
the stable documentation.

- The "Update changelog" job puts the changelog fragments into the changelog.
- The "Release library" job runs in a protected `release` environment. This
  job publishes the library to PyPI with [trusted publishing]. It also makes a
  GitHub release.

```mermaid
graph LR
    SEC(Actions security)
    VUL(Vulnerabilities)
    CS(Code style)
    SMK(Smoke tests)
    T(Tests)
    DS(Doc style)
    DB(Doc build)
    CL(Update changelog)
    BL(Build library)
    DEV(Doc deploy dev)
    REL(Release library)
    STB(Doc deploy stable)

    SEC --> BL
    VUL --> BL
    CS --> SMK
    SMK --> T
    T --> BL
    DS --> DB
    DB --> BL
    BL --> DEV
    BL --> REL
    CL -----> REL
    REL --> STB

    classDef run fill:#592c82,stroke:#3c1e59,stroke-width:3px,color:#fff,font-weight:bold
    classDef skip fill:#d3d3d3,stroke:#a9a9a9,stroke-width:2px,color:#000
    linkStyle default stroke:#592c82,stroke-width:2px
    class SEC,VUL,CS,SMK,T,DS,DB,BL,CL,REL,STB run
    class DEV skip
```

By default, a release tag starts two runs of the CI/CD workflow:

1. The first run updates the changelog. Then it pushes the release tag again
   with the PyAnsys CI bot token. The release jobs do not run.
2. The second run has no changelog fragments. All the jobs in the diagram run,
   and the run publishes the release.

```mermaid
graph LR
    TAG([Push release tag])
    RUN1(Run 1: update changelog and push tag again)
    RUN2(Run 2: check, build, publish, and deploy docs)

    TAG --> RUN1
    RUN1 --> RUN2

    classDef run fill:#592c82,stroke:#3c1e59,stroke-width:3px,color:#fff,font-weight:bold
    classDef start fill:#f5f0fa,stroke:#592c82,stroke-width:3px,color:#3c1e59,font-weight:bold
    linkStyle default stroke:#592c82,stroke-width:2px
    class TAG start
    class RUN1,RUN2 run
```

If your project uses GitHub environments with **Prevent self-review**, use the
same-workflow-run mode. In this mode, one run updates the changelog and
publishes the release. To turn it on, set `same-workflow: true` in the
`doc-deploy-changelog` action. For more information, see the
[release workflow setup].

### Labels workflow

These events start the labels workflow:

- You open or change a pull request.
- You push a change to the label configuration into the `main` branch.

| Job                | Action                         |
|--------------------|--------------------------------|
| Sync labels        | `micnncim/action-label-syncer` |
| Add labels         | `actions/labeler`              |
| Changelog fragment | `doc-changelog`                |

The "Changelog fragment" job makes the changelog fragment for the pull
request. It also makes sure that the title of the pull request obeys the
[Conventional Commits] style.

```mermaid
graph LR
    LS(Sync labels)
    AL(Add labels)
    CF(Changelog fragment)

    LS --> AL
    AL --> CF

    classDef run fill:#592c82,stroke:#3c1e59,stroke-width:3px,color:#fff,font-weight:bold
    linkStyle default stroke:#592c82,stroke-width:2px
    class LS,AL,CF run
```

### Nightly workflow

Use this workflow if your project uses an Ansys product. A schedule starts
this workflow. The workflow tests the library with the latest build of the
product. It also keeps the development documentation up to date.

| Job                | Action                                   |
|--------------------|------------------------------------------|
| Tests              | `tests-pytest` or a job for your project |
| Doc build          | `doc-build`                              |
| Doc deploy dev     | `doc-deploy-dev`                         |

```mermaid
graph LR
    T(Tests)
    DB(Doc build)
    DEV(Doc deploy dev)

    DB --> DEV

    classDef run fill:#592c82,stroke:#3c1e59,stroke-width:3px,color:#fff,font-weight:bold
    linkStyle default stroke:#592c82,stroke-width:2px
    class T,DB,DEV run
```

### Recommended practices for all workflows

- Set `permissions: {}` at the top of the workflow. Give each job only the
  permissions that it needs.
- Set `concurrency` with `group: ${{ github.workflow }}-${{ github.ref }}` and
  `cancel-in-progress: true`. When you push a new commit, this setting stops
  the previous run for the same branch.
- Pin each action to a full commit SHA, for example
  `ansys/actions/code-style@<sha> # v11.2.3`. The `check-actions-security`
  action finds each action that does not use a commit SHA.
- Use Dependabot to update the commit SHAs of the actions.
- If your project has a `uv.lock` file, the actions use this file to install
  the dependencies.
- To make a provenance attestation for the release artifacts, set
  `attest-provenance: true` in the `build-library` action.

[Ansys badge]: https://img.shields.io/badge/Ansys-ffc107.svg?labelColor=black&logo=data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAIAAACQkWg2AAABDklEQVQ4jWNgoDfg5mD8vE7q/3bpVyskbW0sMRUwofHD7Dh5OBkZGBgW7/3W2tZpa2tLQEOyOzeEsfumlK2tbVpaGj4N6jIs1lpsDAwMJ278sveMY2BgCA0NFRISwqkhyQ1q/Nyd3zg4OBgYGNjZ2ePi4rB5loGBhZnhxTLJ/9ulv26Q4uVk1NXV/f///////69du4Zdg78lx//t0v+3S88rFISInD59GqIH2esIJ8G9O2/XVwhjzpw5EAam1xkkBJn/bJX+v1365hxxuCAfH9+3b9/+////48cPuNehNsS7cDEzMTAwMMzb+Q2u4dOnT2vWrMHu9ZtzxP9vl/69RVpCkBlZ3N7enoDXBwEAAA+YYitOilMVAAAAAElFTkSuQmCC
[actions.docs.ansys.com]: https://actions.docs.ansys.com/
[ansys/actions]: https://github.com/ansys/actions/
[CI-CD badge]: https://github.com/ansys/actions/actions/workflows/ci_cd_night.yml/badge.svg
[CI-CD yml]: https://github.com/ansys/actions/actions/workflows/ci_cd_night.yml
[MIT badge]: https://img.shields.io/badge/License-MIT-blue.svg
[MIT url]: https://opensource.org/blog/license/mit
[GitHub workflows]: https://docs.github.com/en/actions/using-workflows/about-workflows/
[release workflow setup]: https://actions.docs.ansys.com/version/stable/release-actions/release-workflow.html
[trusted publishing]: https://docs.pypi.org/trusted-publishers/
[Conventional Commits]: https://www.conventionalcommits.org/
