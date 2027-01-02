.. _ref_release_notes:

Release notes
#############

This document contains the release notes for the Ansys Actions project.

.. vale off

.. towncrier release notes start

`11.2.3 <https://github.com/ansys/actions/releases/tag/v11.2.3>`_ - December 28, 2026
=====================================================================================

.. tab-set::


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump dependency version
          - `#1699 <https://github.com/ansys/actions/pull/1699>`_


`11.2.2 <https://github.com/ansys/actions/releases/tag/v11.2.2>`_ - December 11, 2026
=====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Ensure unzip is available in Windows runners
          - `#1691 <https://github.com/ansys/actions/pull/1691>`_


`11.2.1 <https://github.com/ansys/actions/releases/tag/v11.2.1>`_ - November 24, 2026
=====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Use supported PR titles for migrated PRs
          - `#1664 <https://github.com/ansys/actions/pull/1664>`_

        * - Avoid code-style commit of changes if tag ref_type
          - `#1670 <https://github.com/ansys/actions/pull/1670>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Explicitly set the comparison tag for generated release notes
          - `#1663 <https://github.com/ansys/actions/pull/1663>`_

        * - Clarify the doc-style check step name
          - `#1669 <https://github.com/ansys/actions/pull/1669>`_


`11.2.0 <https://github.com/ansys/actions/releases/tag/v11.2.0>`_ - November 18, 2026
=====================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Add hk-autorelease action for automated releases
          - `#1598 <https://github.com/ansys/actions/pull/1598>`_

        * - Add commit option to code-style action
          - `#1648 <https://github.com/ansys/actions/pull/1648>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Fail when a fail level different than none is provided
          - `#1649 <https://github.com/ansys/actions/pull/1649>`_

        * - MikTex installation logic on Windows
          - `#1652 <https://github.com/ansys/actions/pull/1652>`_

        * - Update path for tool update
          - `#1653 <https://github.com/ansys/actions/pull/1653>`_

        * - Prevent duplicate branch creation in tooling update workflow
          - `#1654 <https://github.com/ansys/actions/pull/1654>`_

        * - Always install Chocolatey packages in Windows doc-build
          - `#1658 <https://github.com/ansys/actions/pull/1658>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update \`\`CONTRIBUTORS.md\`\` with the latest contributors
          - `#1584 <https://github.com/ansys/actions/pull/1584>`_

        * - Update migration guide for v11.2
          - `#1659 <https://github.com/ansys/actions/pull/1659>`_

        * - Revise migration documentation for v11.2
          - `#1660 <https://github.com/ansys/actions/pull/1660>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump project version to 11.2.dev0
          - `#1623 <https://github.com/ansys/actions/pull/1623>`_

        * - Bump the pre-commit-hooks group with 2 updates
          - `#1635 <https://github.com/ansys/actions/pull/1635>`_

        * - Bump jupyter-builder from 1.2.1 to 1.2.3
          - `#1637 <https://github.com/ansys/actions/pull/1637>`_

        * - Bump click from 8.4.2 to 8.5.0
          - `#1638 <https://github.com/ansys/actions/pull/1638>`_

        * - Bump pytest from 9.0.3 to 9.1.1
          - `#1640 <https://github.com/ansys/actions/pull/1640>`_

        * - Bump nodeenv from 1.10.0 to 1.11.0
          - `#1641 <https://github.com/ansys/actions/pull/1641>`_

        * - Bump pyvista/setup-headless-display-action from 5.1.0 to 5.2.0 in /.github/workflows in the cicd-actions group across 1 directory
          - `#1645 <https://github.com/ansys/actions/pull/1645>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v11.1.0rc0
          - `#1573 <https://github.com/ansys/actions/pull/1573>`_

        * - Update CHANGELOG for v11.1.0
          - `#1615 <https://github.com/ansys/actions/pull/1615>`_

        * - Update CHANGELOG for v11.1.1
          - `#1617 <https://github.com/ansys/actions/pull/1617>`_

        * - Update CHANGELOG for v11.1.2
          - `#1619 <https://github.com/ansys/actions/pull/1619>`_

        * - Update CHANGELOG for v11.1.3
          - `#1622 <https://github.com/ansys/actions/pull/1622>`_

        * - Update CHANGELOG for v11.1.4
          - `#1627 <https://github.com/ansys/actions/pull/1627>`_

        * - Remove hacktoberfest label
          - `#1628 <https://github.com/ansys/actions/pull/1628>`_

        * - Update vale version
          - `#1632 <https://github.com/ansys/actions/pull/1632>`_

        * - Update CHANGELOG for v11.1.5
          - `#1647 <https://github.com/ansys/actions/pull/1647>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow skip pdf on doc-build
          - `#1602 <https://github.com/ansys/actions/pull/1602>`_


`11.1.5 <https://github.com/ansys/actions/releases/tag/v11.1.5>`_ - November 03, 2026
=====================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow doc-changelog to select Towncrier config file
          - `#1567 <https://github.com/ansys/actions/pull/1567>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Avoid direct-URL requirements crashing safety
          - `#1646 <https://github.com/ansys/actions/pull/1646>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump importlib-metadata from 9.0.0 to 10.1.0
          - `#1636 <https://github.com/ansys/actions/pull/1636>`_

        * - Bump actions/setup-python from 7.0.0 to 7.1.0 in /_setup-python in the github-actions group across 1 directory
          - `#1639 <https://github.com/ansys/actions/pull/1639>`_

        * - Bump docker/login-action from 4.6.0 to 4.7.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1642 <https://github.com/ansys/actions/pull/1642>`_

        * - Bump the build-related-actions group across 3 directories with 2 updates
          - `#1643 <https://github.com/ansys/actions/pull/1643>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump pypi publish action
          - `#1644 <https://github.com/ansys/actions/pull/1644>`_


`11.1.4 <https://github.com/ansys/actions/releases/tag/v11.1.4>`_ - October 27, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow backticks in pull request titles
          - `#1626 <https://github.com/ansys/actions/pull/1626>`_


`11.1.3 <https://github.com/ansys/actions/releases/tag/v11.1.3>`_ - October 23, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Improve robustness of prerelease documentation cleanups
          - `#1620 <https://github.com/ansys/actions/pull/1620>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Remove stale fragment files
          - `#1621 <https://github.com/ansys/actions/pull/1621>`_


`11.1.2 <https://github.com/ansys/actions/releases/tag/v11.1.2>`_ - October 23, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - MacOS compatibility issues in GH permission checker
          - `#1618 <https://github.com/ansys/actions/pull/1618>`_


`11.1.1 <https://github.com/ansys/actions/releases/tag/v11.1.1>`_ - October 22, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Release workflow
          - `#1616 <https://github.com/ansys/actions/pull/1616>`_


`11.1.0 <https://github.com/ansys/actions/releases/tag/v11.1.0>`_ - October 22, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Check job permissions and warn if not enough
          - `#1410 <https://github.com/ansys/actions/pull/1410>`_

        * - Add uv audit in check vulnerability
          - `#1498 <https://github.com/ansys/actions/pull/1498>`_

        * - LFS support during checkout
          - `#1531 <https://github.com/ansys/actions/pull/1531>`_

        * - Improve releasing with \`doc-deploy-changelog\` action
          - `#1568 <https://github.com/ansys/actions/pull/1568>`_

        * - \`click\` for check-vulnerabilities script inputs
          - `#1579 <https://github.com/ansys/actions/pull/1579>`_

        * - Allow release notes from a file in release-github action
          - `#1581 <https://github.com/ansys/actions/pull/1581>`_

        * - Guardrails against symbols in PR titles
          - `#1597 <https://github.com/ansys/actions/pull/1597>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Dependabot(uv) update issues
          - `#1474 <https://github.com/ansys/actions/pull/1474>`_

        * - Reorder \`doc-deploy-stable\` action steps to allow uv caching
          - `#1532 <https://github.com/ansys/actions/pull/1532>`_

        * - Avoid silent PR cleanup failures
          - `#1566 <https://github.com/ansys/actions/pull/1566>`_

        * - Align uv install behavior with poetry
          - `#1569 <https://github.com/ansys/actions/pull/1569>`_

        * - Run doc-style dependency install in an isolated virtualenv
          - `#1570 <https://github.com/ansys/actions/pull/1570>`_

        * - Tolerate reviewer assignment race
          - `#1576 <https://github.com/ansys/actions/pull/1576>`_

        * - Format GitHub release notes headers correctly
          - `#1580 <https://github.com/ansys/actions/pull/1580>`_

        * - Rendered default values for boolean inputs
          - `#1583 <https://github.com/ansys/actions/pull/1583>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Document multiple-file Vale input for doc-style
          - `#1501 <https://github.com/ansys/actions/pull/1501>`_

        * - Update \`\`CONTRIBUTORS.md\`\` with the latest contributors
          - `#1517 <https://github.com/ansys/actions/pull/1517>`_

        * - Document doc-deploy-dev PR write permission
          - `#1565 <https://github.com/ansys/actions/pull/1565>`_

        * - Update wrong fragment file information
          - `#1574 <https://github.com/ansys/actions/pull/1574>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.16.0 to 0.16.1 in the pre-commit-hooks group
          - `#1460 <https://github.com/ansys/actions/pull/1460>`_

        * - Bump ruff from 0.16.0 to 0.16.1
          - `#1462 <https://github.com/ansys/actions/pull/1462>`_

        * - Bump ty from 0.0.61 to 0.0.65
          - `#1464 <https://github.com/ansys/actions/pull/1464>`_

        * - Bump ty from 0.0.65 to 0.0.66
          - `#1481 <https://github.com/ansys/actions/pull/1481>`_

        * - Bump the pre-commit-hooks group with 2 updates
          - `#1490 <https://github.com/ansys/actions/pull/1490>`_, `#1587 <https://github.com/ansys/actions/pull/1587>`_, `#1604 <https://github.com/ansys/actions/pull/1604>`_

        * - Bump ruff from 0.16.1 to 0.16.2
          - `#1491 <https://github.com/ansys/actions/pull/1491>`_

        * - Bump tox from 4.58.0 to 4.59.0
          - `#1495 <https://github.com/ansys/actions/pull/1495>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#1496 <https://github.com/ansys/actions/pull/1496>`_, `#1511 <https://github.com/ansys/actions/pull/1511>`_

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.16.2 to 0.16.3 in the pre-commit-hooks group
          - `#1505 <https://github.com/ansys/actions/pull/1505>`_

        * - Bump ruff from 0.16.2 to 0.16.3
          - `#1506 <https://github.com/ansys/actions/pull/1506>`_

        * - Bump tox from 4.59.0 to 4.60.0
          - `#1507 <https://github.com/ansys/actions/pull/1507>`_

        * - Bump ty from 0.0.66 to 0.0.73
          - `#1509 <https://github.com/ansys/actions/pull/1509>`_

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.16.3 to 0.16.4 in the pre-commit-hooks group across 1 directory
          - `#1519 <https://github.com/ansys/actions/pull/1519>`_

        * - Bump ruff from 0.16.3 to 0.16.4
          - `#1522 <https://github.com/ansys/actions/pull/1522>`_

        * - Bump ty from 0.0.73 to 0.0.74
          - `#1523 <https://github.com/ansys/actions/pull/1523>`_

        * - Bump ruff from 0.16.4 to 0.16.5
          - `#1541 <https://github.com/ansys/actions/pull/1541>`_

        * - Bump prek from 0.4.14 to 0.5.0
          - `#1542 <https://github.com/ansys/actions/pull/1542>`_

        * - Bump ty from 0.0.74 to 0.0.77
          - `#1544 <https://github.com/ansys/actions/pull/1544>`_

        * - Update dependencies
          - `#1553 <https://github.com/ansys/actions/pull/1553>`_

        * - Bump prek from 0.5.0 to 0.5.2
          - `#1554 <https://github.com/ansys/actions/pull/1554>`_

        * - Bump fastcore from 2.2.13 to 2.2.22
          - `#1555 <https://github.com/ansys/actions/pull/1555>`_

        * - Bump uv from 0.12.1 to 0.12.10
          - `#1556 <https://github.com/ansys/actions/pull/1556>`_

        * - Bump ruff from 0.16.5 to 0.16.6
          - `#1557 <https://github.com/ansys/actions/pull/1557>`_

        * - Bump zizmor from 1.29.0 to 1.30.0
          - `#1558 <https://github.com/ansys/actions/pull/1558>`_

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.16.4 to 0.16.6 in the pre-commit-hooks group across 1 directory
          - `#1559 <https://github.com/ansys/actions/pull/1559>`_

        * - Bump the build-related-actions group across 1 directory with 2 updates
          - `#1560 <https://github.com/ansys/actions/pull/1560>`_

        * - Bump the release-related-actions group across 2 directories with 1 update
          - `#1561 <https://github.com/ansys/actions/pull/1561>`_

        * - Bump pyvista/setup-headless-display-action from 5.0.0 to 5.1.0 in /.github/workflows in the cicd-actions group across 1 directory
          - `#1586 <https://github.com/ansys/actions/pull/1586>`_

        * - Bump uv from 0.12.10 to 0.12.18
          - `#1588 <https://github.com/ansys/actions/pull/1588>`_

        * - Bump marshmallow from 4.3.0 to 4.3.1
          - `#1589 <https://github.com/ansys/actions/pull/1589>`_

        * - Bump jupyterlab from 4.6.2 to 4.6.4
          - `#1590 <https://github.com/ansys/actions/pull/1590>`_

        * - Bump the build-related-actions group across 3 directories with 2 updates
          - `#1591 <https://github.com/ansys/actions/pull/1591>`_, `#1611 <https://github.com/ansys/actions/pull/1611>`_

        * - Bump ansys-sphinx-theme from 1.10.0 to 1.11.0
          - `#1592 <https://github.com/ansys/actions/pull/1592>`_

        * - Bump pytest-randomly from 4.1.0 to 5.0.0
          - `#1593 <https://github.com/ansys/actions/pull/1593>`_

        * - Bump pyproject-hooks from 1.2.0 to 1.3.3
          - `#1605 <https://github.com/ansys/actions/pull/1605>`_

        * - Bump json5 from 0.15.0 to 0.17.3
          - `#1606 <https://github.com/ansys/actions/pull/1606>`_

        * - Bump joblib from 1.5.3 to 1.6.0
          - `#1607 <https://github.com/ansys/actions/pull/1607>`_

        * - Bump tox from 4.60.0 to 4.65.5
          - `#1608 <https://github.com/ansys/actions/pull/1608>`_

        * - Bump towncrier from 25.8.0 to 26.9.0
          - `#1609 <https://github.com/ansys/actions/pull/1609>`_

        * - Bump the github-actions group across 12 directories with 2 updates
          - `#1610 <https://github.com/ansys/actions/pull/1610>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v11.0.0
          - `#1470 <https://github.com/ansys/actions/pull/1470>`_

        * - Bump dev version
          - `#1471 <https://github.com/ansys/actions/pull/1471>`_

        * - Update CHANGELOG for v11.0.1
          - `#1477 <https://github.com/ansys/actions/pull/1477>`_

        * - Update CHANGELOG for v11.0.2
          - `#1486 <https://github.com/ansys/actions/pull/1486>`_

        * - Update CHANGELOG for v11.0.3
          - `#1488 <https://github.com/ansys/actions/pull/1488>`_

        * - Update CHANGELOG for v11.0.4
          - `#1514 <https://github.com/ansys/actions/pull/1514>`_

        * - Update dependabot configuration
          - `#1516 <https://github.com/ansys/actions/pull/1516>`_

        * - Update CHANGELOG for v11.0.5
          - `#1526 <https://github.com/ansys/actions/pull/1526>`_

        * - Update CHANGELOG for v11.0.6
          - `#1534 <https://github.com/ansys/actions/pull/1534>`_

        * - Delay dependabot update to monthly
          - `#1539 <https://github.com/ansys/actions/pull/1539>`_

        * - Update CHANGELOG for v11.0.8
          - `#1547 <https://github.com/ansys/actions/pull/1547>`_

        * - Rework subaction usage to leverage local path
          - `#1548 <https://github.com/ansys/actions/pull/1548>`_

        * - Update refs in workflows to self-repository syntax
          - `#1562 <https://github.com/ansys/actions/pull/1562>`_

        * - Update migration guide for v11.1 pre-release
          - `#1571 <https://github.com/ansys/actions/pull/1571>`_

        * - Remove third party actions
          - `#1599 <https://github.com/ansys/actions/pull/1599>`_

        * - Add zizmor hook
          - `#1600 <https://github.com/ansys/actions/pull/1600>`_

        * - Update migration guide for stable release for v11.1
          - `#1603 <https://github.com/ansys/actions/pull/1603>`_

        * - Update pip, certifi, prek and virtualenv
          - `#1614 <https://github.com/ansys/actions/pull/1614>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Reduce release note body size and add cmd
          - `#1527 <https://github.com/ansys/actions/pull/1527>`_

        * - Update check-licenses to exclude non-runtime dependencies during checks
          - `#1535 <https://github.com/ansys/actions/pull/1535>`_

        * - Use lockfile to generate wheelhouse
          - `#1549 <https://github.com/ansys/actions/pull/1549>`_

        * - Reference inner action with new syntax
          - `#1550 <https://github.com/ansys/actions/pull/1550>`_

        * - Remove quarto setup action
          - `#1552 <https://github.com/ansys/actions/pull/1552>`_

        * - Exclude build and wheel from generated wheelhouse
          - `#1563 <https://github.com/ansys/actions/pull/1563>`_

        * - Use --no-default-groups with uv sync
          - `#1585 <https://github.com/ansys/actions/pull/1585>`_

        * - Update migrator bot message to render nicely
          - `#1594 <https://github.com/ansys/actions/pull/1594>`_


`11.1.0rc0 <https://github.com/ansys/actions/releases/tag/v11.1.0rc0>`_ - September 17, 2026
============================================================================================

.. tab-set::


  .. tab-item:: Breaking

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Add setup python step in doc-style
          - `#1551 <https://github.com/ansys/actions/pull/1551>`_


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Add uv audit in check vulnerability
          - `#1498 <https://github.com/ansys/actions/pull/1498>`_

        * - LFS support during checkout
          - `#1531 <https://github.com/ansys/actions/pull/1531>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Align uv project installation in `code-style` with Poetry by installing dev dependencies when `uv.lock` is present
          - `#926 <https://github.com/ansys/actions/pull/926>`_

        * - Dependabot(uv) update issues
          - `#1474 <https://github.com/ansys/actions/pull/1474>`_

        * - Reorder \`doc-deploy-stable\` action steps to allow uv caching
          - `#1532 <https://github.com/ansys/actions/pull/1532>`_

        * - Avoid silent PR cleanup failures
          - `#1566 <https://github.com/ansys/actions/pull/1566>`_

        * - Align uv install behavior with poetry
          - `#1569 <https://github.com/ansys/actions/pull/1569>`_

        * - Run doc-style dependency install in an isolated virtualenv
          - `#1570 <https://github.com/ansys/actions/pull/1570>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update \`\`CONTRIBUTORS.md\`\` with the latest contributors
          - `#1517 <https://github.com/ansys/actions/pull/1517>`_

        * - Document doc-deploy-dev PR write permission
          - `#1565 <https://github.com/ansys/actions/pull/1565>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.16.0 to 0.16.1 in the pre-commit-hooks group
          - `#1460 <https://github.com/ansys/actions/pull/1460>`_

        * - Bump ruff from 0.16.0 to 0.16.1
          - `#1462 <https://github.com/ansys/actions/pull/1462>`_

        * - Bump ty from 0.0.61 to 0.0.65
          - `#1464 <https://github.com/ansys/actions/pull/1464>`_

        * - Bump ty from 0.0.65 to 0.0.66
          - `#1481 <https://github.com/ansys/actions/pull/1481>`_

        * - Bump the pre-commit-hooks group with 2 updates
          - `#1490 <https://github.com/ansys/actions/pull/1490>`_

        * - Bump ruff from 0.16.1 to 0.16.2
          - `#1491 <https://github.com/ansys/actions/pull/1491>`_

        * - Bump tox from 4.58.0 to 4.59.0
          - `#1495 <https://github.com/ansys/actions/pull/1495>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#1496 <https://github.com/ansys/actions/pull/1496>`_, `#1511 <https://github.com/ansys/actions/pull/1511>`_

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.16.2 to 0.16.3 in the pre-commit-hooks group
          - `#1505 <https://github.com/ansys/actions/pull/1505>`_

        * - Bump ruff from 0.16.2 to 0.16.3
          - `#1506 <https://github.com/ansys/actions/pull/1506>`_

        * - Bump tox from 4.59.0 to 4.60.0
          - `#1507 <https://github.com/ansys/actions/pull/1507>`_

        * - Bump ty from 0.0.66 to 0.0.73
          - `#1509 <https://github.com/ansys/actions/pull/1509>`_

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.16.3 to 0.16.4 in the pre-commit-hooks group across 1 directory
          - `#1519 <https://github.com/ansys/actions/pull/1519>`_

        * - Bump ruff from 0.16.3 to 0.16.4
          - `#1522 <https://github.com/ansys/actions/pull/1522>`_

        * - Bump ty from 0.0.73 to 0.0.74
          - `#1523 <https://github.com/ansys/actions/pull/1523>`_

        * - Bump ruff from 0.16.4 to 0.16.5
          - `#1541 <https://github.com/ansys/actions/pull/1541>`_

        * - Bump prek from 0.4.14 to 0.5.0
          - `#1542 <https://github.com/ansys/actions/pull/1542>`_

        * - Bump ty from 0.0.74 to 0.0.77
          - `#1544 <https://github.com/ansys/actions/pull/1544>`_

        * - Update dependencies
          - `#1553 <https://github.com/ansys/actions/pull/1553>`_

        * - Bump prek from 0.5.0 to 0.5.2
          - `#1554 <https://github.com/ansys/actions/pull/1554>`_

        * - Bump fastcore from 2.2.13 to 2.2.22
          - `#1555 <https://github.com/ansys/actions/pull/1555>`_

        * - Bump uv from 0.12.1 to 0.12.10
          - `#1556 <https://github.com/ansys/actions/pull/1556>`_

        * - Bump ruff from 0.16.5 to 0.16.6
          - `#1557 <https://github.com/ansys/actions/pull/1557>`_

        * - Bump zizmor from 1.29.0 to 1.30.0
          - `#1558 <https://github.com/ansys/actions/pull/1558>`_

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.16.4 to 0.16.6 in the pre-commit-hooks group across 1 directory
          - `#1559 <https://github.com/ansys/actions/pull/1559>`_

        * - Bump the build-related-actions group across 1 directory with 2 updates
          - `#1560 <https://github.com/ansys/actions/pull/1560>`_

        * - Bump the release-related-actions group across 2 directories with 1 update
          - `#1561 <https://github.com/ansys/actions/pull/1561>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v11.0.0
          - `#1470 <https://github.com/ansys/actions/pull/1470>`_

        * - Bump dev version
          - `#1471 <https://github.com/ansys/actions/pull/1471>`_

        * - Update CHANGELOG for v11.0.1
          - `#1477 <https://github.com/ansys/actions/pull/1477>`_

        * - Update CHANGELOG for v11.0.2
          - `#1486 <https://github.com/ansys/actions/pull/1486>`_

        * - Update CHANGELOG for v11.0.3
          - `#1488 <https://github.com/ansys/actions/pull/1488>`_

        * - Update CHANGELOG for v11.0.4
          - `#1514 <https://github.com/ansys/actions/pull/1514>`_

        * - Update dependabot configuration
          - `#1516 <https://github.com/ansys/actions/pull/1516>`_

        * - Update CHANGELOG for v11.0.5
          - `#1526 <https://github.com/ansys/actions/pull/1526>`_

        * - Update CHANGELOG for v11.0.6
          - `#1534 <https://github.com/ansys/actions/pull/1534>`_

        * - Delay dependabot update to monthly
          - `#1539 <https://github.com/ansys/actions/pull/1539>`_

        * - Update CHANGELOG for v11.0.8
          - `#1547 <https://github.com/ansys/actions/pull/1547>`_

        * - Rework subaction usage to leverage local path
          - `#1548 <https://github.com/ansys/actions/pull/1548>`_

        * - Update refs in workflows to self-repository syntax
          - `#1562 <https://github.com/ansys/actions/pull/1562>`_

        * - Update migration guide for v11.1 pre-release
          - `#1571 <https://github.com/ansys/actions/pull/1571>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Reduce release note body size and add cmd
          - `#1527 <https://github.com/ansys/actions/pull/1527>`_

        * - Update check-licenses to exclude non-runtime dependencies during checks
          - `#1535 <https://github.com/ansys/actions/pull/1535>`_

        * - Use lockfile to generate wheelhouse
          - `#1549 <https://github.com/ansys/actions/pull/1549>`_

        * - Reference inner action with new syntax
          - `#1550 <https://github.com/ansys/actions/pull/1550>`_

        * - Remove quarto setup action
          - `#1552 <https://github.com/ansys/actions/pull/1552>`_

        * - Exclude build and wheel from generated wheelhouse
          - `#1563 <https://github.com/ansys/actions/pull/1563>`_


`11.0.8 <https://github.com/ansys/actions/releases/tag/v11.0.8>`_ - September 07, 2026
======================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - SEO improvements
          - `#1538 <https://github.com/ansys/actions/pull/1538>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Error message rendering in doc-deploy-changelog
          - `#1536 <https://github.com/ansys/actions/pull/1536>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump pyvista/setup-headless-display-action from 4.3 to 5.0 in /.github/workflows in the cicd-actions group across 1 directory
          - `#1521 <https://github.com/ansys/actions/pull/1521>`_


`11.0.6 <https://github.com/ansys/actions/releases/tag/v11.0.6>`_ - September 02, 2026
======================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Tag check for releases
          - `#1533 <https://github.com/ansys/actions/pull/1533>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump pygithub from 2.9.1 to 2.10.0
          - `#1520 <https://github.com/ansys/actions/pull/1520>`_

        * - Bump ghapi from 2.0.5 to 2.1.2
          - `#1524 <https://github.com/ansys/actions/pull/1524>`_


`11.0.5 <https://github.com/ansys/actions/releases/tag/v11.0.5>`_ - August 31, 2026
===================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump fastcore from 2.2.0 to 2.2.13
          - `#1508 <https://github.com/ansys/actions/pull/1508>`_

        * - Bump prek from 0.4.13 to 0.4.14
          - `#1510 <https://github.com/ansys/actions/pull/1510>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Remove \`skip-existing\` input for release-pypi-private
          - `#1518 <https://github.com/ansys/actions/pull/1518>`_

        * - Remove reference to skip existing in other release actions
          - `#1525 <https://github.com/ansys/actions/pull/1525>`_


`11.0.4 <https://github.com/ansys/actions/releases/tag/v11.0.4>`_ - August 27, 2026
===================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow to skip latex install
          - `#1497 <https://github.com/ansys/actions/pull/1497>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Delete local tags before recreating in rolling release
          - `#1489 <https://github.com/ansys/actions/pull/1489>`_

        * - Make version check optional for private pypi publish
          - `#1500 <https://github.com/ansys/actions/pull/1500>`_

        * - Build-library for projects not using uv lockfiles
          - `#1503 <https://github.com/ansys/actions/pull/1503>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Add disclaimer to the disclaimer on check-vulnerabilities
          - `#1504 <https://github.com/ansys/actions/pull/1504>`_

        * - Update vulnerability documentation on safety local scanning
          - `#1512 <https://github.com/ansys/actions/pull/1512>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump ansys-sphinx-theme from 1.9.0 to 1.10.0
          - `#1480 <https://github.com/ansys/actions/pull/1480>`_

        * - Bump prek from 0.4.12 to 0.4.13
          - `#1492 <https://github.com/ansys/actions/pull/1492>`_

        * - Bump wheel from 0.47.0 to 0.48.0
          - `#1493 <https://github.com/ansys/actions/pull/1493>`_

        * - Bump pre-commit from 4.6.1 to 4.6.2
          - `#1494 <https://github.com/ansys/actions/pull/1494>`_


`11.0.3 <https://github.com/ansys/actions/releases/tag/v11.0.3>`_ - August 18, 2026
===================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Use \`uv run python\` for version lookup when uv is available
          - `#1487 <https://github.com/ansys/actions/pull/1487>`_


`11.0.2 <https://github.com/ansys/actions/releases/tag/v11.0.2>`_ - August 13, 2026
===================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Ignore .python-version file when detected
          - `#1485 <https://github.com/ansys/actions/pull/1485>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump prek from 0.4.11 to 0.4.12
          - `#1478 <https://github.com/ansys/actions/pull/1478>`_

        * - Bump packaging from 26.2 to 26.3
          - `#1479 <https://github.com/ansys/actions/pull/1479>`_

        * - Bump zizmor from 1.28.0 to 1.29.0
          - `#1482 <https://github.com/ansys/actions/pull/1482>`_

        * - Bump the github-actions group across 2 directories with 1 update
          - `#1483 <https://github.com/ansys/actions/pull/1483>`_

        * - Bump pypa/cibuildwheel from 4.1.1 to 4.2.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1484 <https://github.com/ansys/actions/pull/1484>`_


`11.0.1 <https://github.com/ansys/actions/releases/tag/v11.0.1>`_ - August 11, 2026
===================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update handling of \`optional-dependencies-name\` and \`group-dependencies-name\` in tests-pytest action
          - `#1476 <https://github.com/ansys/actions/pull/1476>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump ghapi from 2.0.3 to 2.0.5
          - `#1463 <https://github.com/ansys/actions/pull/1463>`_

        * - Bump actions/checkout from 7.0.0 to 7.0.1 in /.github/workflows in the github-actions group across 1 directory
          - `#1465 <https://github.com/ansys/actions/pull/1465>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Deprecate the build-ci-wheels action
          - `#1459 <https://github.com/ansys/actions/pull/1459>`_


`11.0.0 <https://github.com/ansys/actions/releases/tag/v11.0.0>`_ - August 10, 2026
===================================================================================

.. tab-set::


  .. tab-item:: Breaking

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Deprecation of release-pypi-* actions
          - `#1340 <https://github.com/ansys/actions/pull/1340>`_

        * - Removal of deprecated \`\`generate_release_notes\`\` input in the \`\`release-github\`\` action
          - `#1348 <https://github.com/ansys/actions/pull/1348>`_

        * - Remove deprecated inputs
          - `#1376 <https://github.com/ansys/actions/pull/1376>`_


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Cookiecutter uses BSD-3 (permitted)
          - `#1292 <https://github.com/ansys/actions/pull/1292>`_

        * - Accepting caio package
          - `#1306 <https://github.com/ansys/actions/pull/1306>`_

        * - Ignore clr_loader since it's MIT
          - `#1314 <https://github.com/ansys/actions/pull/1314>`_

        * - Pre-commit automatic update using dependabot
          - `#1329 <https://github.com/ansys/actions/pull/1329>`_

        * - Doc-deploy-custom-path action
          - `#1374 <https://github.com/ansys/actions/pull/1374>`_

        * - Use uv lock file
          - `#1427 <https://github.com/ansys/actions/pull/1427>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Geometry doc build
          - `#1327 <https://github.com/ansys/actions/pull/1327>`_

        * - Pyansys geometry doc-build in tests
          - `#1380 <https://github.com/ansys/actions/pull/1380>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update \`\`CONTRIBUTORS.md\`\` with the latest contributors
          - `#1304 <https://github.com/ansys/actions/pull/1304>`_

        * - Update examples with permissions
          - `#1355 <https://github.com/ansys/actions/pull/1355>`_

        * - Disclaimer on security checks
          - `#1422 <https://github.com/ansys/actions/pull/1422>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump actions/labeler from 6.0.1 to 6.1.0 in /.github/workflows in the github-actions group across 1 directory
          - `#1312 <https://github.com/ansys/actions/pull/1312>`_

        * - Bump ansys-sphinx-theme from 1.7.2 to 1.8.0 in /requirements
          - `#1320 <https://github.com/ansys/actions/pull/1320>`_

        * - Update click requirement from <9,>=8.3.3 to >=8.4.0,<9 in /check-vulnerabilities
          - `#1330 <https://github.com/ansys/actions/pull/1330>`_

        * - Bump fastcore from 1.13.0 to 1.13.2 in /hk-package-clean-except
          - `#1331 <https://github.com/ansys/actions/pull/1331>`_

        * - Bump ansys-sphinx-theme from 1.8.0 to 1.8.1 in /requirements
          - `#1333 <https://github.com/ansys/actions/pull/1333>`_

        * - Bump the pre-commit-hooks group with 2 updates
          - `#1334 <https://github.com/ansys/actions/pull/1334>`_

        * - Bump ansys-sphinx-theme from 1.8.1 to 1.8.2 in /requirements
          - `#1335 <https://github.com/ansys/actions/pull/1335>`_

        * - Bump docker/login-action from 4.1.0 to 4.2.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1346 <https://github.com/ansys/actions/pull/1346>`_

        * - Bump prek from 0.4.1 to 0.4.3
          - `#1352 <https://github.com/ansys/actions/pull/1352>`_

        * - Bump docker/setup-qemu-action from 4.0.0 to 4.1.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1354 <https://github.com/ansys/actions/pull/1354>`_

        * - Bump safety from 3.8.0 to 3.8.1
          - `#1360 <https://github.com/ansys/actions/pull/1360>`_

        * - Bump the github-actions group across 18 directories with 1 update
          - `#1361 <https://github.com/ansys/actions/pull/1361>`_, `#1384 <https://github.com/ansys/actions/pull/1384>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#1362 <https://github.com/ansys/actions/pull/1362>`_, `#1416 <https://github.com/ansys/actions/pull/1416>`_, `#1431 <https://github.com/ansys/actions/pull/1431>`_

        * - Bump pyjwt into v2.13.0
          - `#1365 <https://github.com/ansys/actions/pull/1365>`_

        * - Bump cryptography into v49.0.0
          - `#1366 <https://github.com/ansys/actions/pull/1366>`_

        * - Bump check-jsonschema from 0.37.2 to 0.37.2 in the pre-commit-hooks group
          - `#1367 <https://github.com/ansys/actions/pull/1367>`_

        * - Bump wcwidth from 0.7.0 to 0.8.1
          - `#1368 <https://github.com/ansys/actions/pull/1368>`_

        * - Bump prek from 0.4.3 to 0.4.4
          - `#1370 <https://github.com/ansys/actions/pull/1370>`_

        * - Bump pypa/cibuildwheel from 3.4.1 to 4.0.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1371 <https://github.com/ansys/actions/pull/1371>`_

        * - Bump prek from 0.4.4 to 0.4.5
          - `#1381 <https://github.com/ansys/actions/pull/1381>`_

        * - Bump ansys-sphinx-theme from 1.8.2 to 1.9.0 in /requirements
          - `#1382 <https://github.com/ansys/actions/pull/1382>`_

        * - Bump fastcore from 1.13.3 to 1.13.5
          - `#1383 <https://github.com/ansys/actions/pull/1383>`_

        * - Bump awalsh128/cache-apt-pkgs-action from 1.6.0 to 1.6.1 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#1385 <https://github.com/ansys/actions/pull/1385>`_

        * - Bump pypa/cibuildwheel from 4.0.0 to 4.1.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1386 <https://github.com/ansys/actions/pull/1386>`_

        * - Bump https://github.com/ansys/pre-commit-hooks from v0.7.2 to 0.8.0 in the pre-commit-hooks group
          - `#1393 <https://github.com/ansys/actions/pull/1393>`_

        * - Bump prettytable from 3.17.0 to 3.18.0
          - `#1395 <https://github.com/ansys/actions/pull/1395>`_

        * - Bump the github-actions group across 2 directories with 2 updates
          - `#1397 <https://github.com/ansys/actions/pull/1397>`_

        * - Bump awalsh128/cache-apt-pkgs-action from 1.6.1 to 1.6.2 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#1398 <https://github.com/ansys/actions/pull/1398>`_

        * - Bump the release-related-actions group across 2 directories with 1 update
          - `#1399 <https://github.com/ansys/actions/pull/1399>`_, `#1421 <https://github.com/ansys/actions/pull/1421>`_

        * - Bump https://github.com/python-jsonschema/check-jsonschema from 0.37.3 to 0.37.4 in the pre-commit-hooks group
          - `#1403 <https://github.com/ansys/actions/pull/1403>`_

        * - Bump the github-actions group across 2 directories with 1 update
          - `#1404 <https://github.com/ansys/actions/pull/1404>`_, `#1453 <https://github.com/ansys/actions/pull/1453>`_

        * - Bump awalsh128/cache-apt-pkgs-action from 1.6.2 to 1.6.3 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#1405 <https://github.com/ansys/actions/pull/1405>`_

        * - Bump docker/setup-qemu-action from 4.1.0 to 4.2.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1406 <https://github.com/ansys/actions/pull/1406>`_

        * - Bump actions/labeler from 6.1.0 to 6.2.0 in /.github/workflows in the github-actions group across 1 directory
          - `#1414 <https://github.com/ansys/actions/pull/1414>`_

        * - Bump docker/login-action from 4.2.0 to 4.4.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1415 <https://github.com/ansys/actions/pull/1415>`_

        * - Bump ghapi from 1.0.14 to 2.0.1
          - `#1419 <https://github.com/ansys/actions/pull/1419>`_

        * - Bump fastcore from 1.14.5 to 2.1.0
          - `#1420 <https://github.com/ansys/actions/pull/1420>`_

        * - Bump zizmor from 1.26.1 to 1.28.0
          - `#1429 <https://github.com/ansys/actions/pull/1429>`_

        * - Bump the github-actions group across 19 directories with 4 updates
          - `#1430 <https://github.com/ansys/actions/pull/1430>`_

        * - Bump pypa/gh-action-pypi-publish from 1.14.0 to 1.14.1 in /.github/workflows in the release-related-actions group across 1 directory
          - `#1432 <https://github.com/ansys/actions/pull/1432>`_

        * - Bump tomlkit from 0.15.0 to 0.15.1
          - `#1433 <https://github.com/ansys/actions/pull/1433>`_

        * - Bump ghapi from 2.0.1 to 2.0.3
          - `#1434 <https://github.com/ansys/actions/pull/1434>`_

        * - Bump docker/login-action from 4.4.0 to 4.5.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1436 <https://github.com/ansys/actions/pull/1436>`_

        * - Bump ansys-sphinx-theme from 1.9.0 to 1.10.0 in /requirements
          - `#1447 <https://github.com/ansys/actions/pull/1447>`_

        * - Bump https://github.com/astral-sh/ruff-pre-commit from v0.15.22 to 0.16.0 in the pre-commit-hooks group
          - `#1448 <https://github.com/ansys/actions/pull/1448>`_

        * - Bump click from 8.4.1 to 8.4.2
          - `#1449 <https://github.com/ansys/actions/pull/1449>`_

        * - Bump pre-commit from 4.6.0 to 4.6.1
          - `#1450 <https://github.com/ansys/actions/pull/1450>`_

        * - Bump twine from 6.2.0 to 7.0.0
          - `#1451 <https://github.com/ansys/actions/pull/1451>`_

        * - Bump prek from 0.4.5 to 0.4.11
          - `#1452 <https://github.com/ansys/actions/pull/1452>`_

        * - Bump docker/login-action from 4.5.0 to 4.6.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1454 <https://github.com/ansys/actions/pull/1454>`_

        * - Bump pypa/cibuildwheel from 4.1.0 to 4.1.1 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1455 <https://github.com/ansys/actions/pull/1455>`_

        * - Bump pypa/gh-action-pypi-publish from 1.14.1 to 1.14.2 in /.github/workflows in the release-related-actions group across 1 directory
          - `#1456 <https://github.com/ansys/actions/pull/1456>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update CHANGELOG for v10.3.0
          - `#1288 <https://github.com/ansys/actions/pull/1288>`_

        * - Bump main branch version
          - `#1289 <https://github.com/ansys/actions/pull/1289>`_

        * - Add PSF license in full form to accepted licenses
          - `#1298 <https://github.com/ansys/actions/pull/1298>`_

        * - Update CHANGELOG for v10.3.1
          - `#1311 <https://github.com/ansys/actions/pull/1311>`_

        * - Pin actions dependencies
          - `#1321 <https://github.com/ansys/actions/pull/1321>`_

        * - Update CHANGELOG for v10.3.2
          - `#1326 <https://github.com/ansys/actions/pull/1326>`_

        * - Update how \`doc-style\` action calls \`vale-cli/vale-action\` behind the scenes
          - `#1336 <https://github.com/ansys/actions/pull/1336>`_

        * - Support Python 3.14
          - `#1337 <https://github.com/ansys/actions/pull/1337>`_

        * - Remove deprecation notes from safety scan output
          - `#1341 <https://github.com/ansys/actions/pull/1341>`_

        * - Update CHANGELOG for v10.3.3
          - `#1388 <https://github.com/ansys/actions/pull/1388>`_

        * - Pin zizmor version via requirements file
          - `#1389 <https://github.com/ansys/actions/pull/1389>`_

        * - Add ruff check and format
          - `#1390 <https://github.com/ansys/actions/pull/1390>`_

        * - Prettytable dependency pinning
          - `#1400 <https://github.com/ansys/actions/pull/1400>`_

        * - Ignore patch updates for uv package ecosystem
          - `#1401 <https://github.com/ansys/actions/pull/1401>`_

        * - Update CHANGELOG for v10.3.4
          - `#1408 <https://github.com/ansys/actions/pull/1408>`_

        * - Update release testing
          - `#1409 <https://github.com/ansys/actions/pull/1409>`_

        * - Improvement to release testing
          - `#1412 <https://github.com/ansys/actions/pull/1412>`_

        * - Update CHANGELOG for v10.3.5
          - `#1417 <https://github.com/ansys/actions/pull/1417>`_

        * - Update the handling of uv dependabot updates
          - `#1425 <https://github.com/ansys/actions/pull/1425>`_

        * - Update migration guide for \`v11\` release
          - `#1426 <https://github.com/ansys/actions/pull/1426>`_

        * - Add workflow to test uv lockfiles
          - `#1439 <https://github.com/ansys/actions/pull/1439>`_

        * - Update missing or outdated files
          - `#1441 <https://github.com/ansys/actions/pull/1441>`_

        * - Update CHANGELOG for v10.3.6
          - `#1444 <https://github.com/ansys/actions/pull/1444>`_

        * - Reorganize ci tests
          - `#1466 <https://github.com/ansys/actions/pull/1466>`_

        * - Update migration guide
          - `#1467 <https://github.com/ansys/actions/pull/1467>`_

        * - Revert \"build(uv): bump fastcore from 2.1.0 to 2.1.16 (#1461)\"
          - `#1468 <https://github.com/ansys/actions/pull/1468>`_

        * - Bump default python version
          - `#1469 <https://github.com/ansys/actions/pull/1469>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update project+targets installation logic in check-licenses action
          - `#1347 <https://github.com/ansys/actions/pull/1347>`_

        * - Rm dead code and extend exception msg
          - `#1349 <https://github.com/ansys/actions/pull/1349>`_

        * - Updates to group/optional dependencies installation in doc-build action
          - `#1350 <https://github.com/ansys/actions/pull/1350>`_

        * - Fix default input value
          - `#1359 <https://github.com/ansys/actions/pull/1359>`_

        * - Split check licenses logic into separate steps
          - `#1363 <https://github.com/ansys/actions/pull/1363>`_


`10.3.6 <https://github.com/ansys/actions/releases/tag/v10.3.6>`_ - August 03, 2026
===================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Pin the nltk version being installed
          - `#1442 <https://github.com/ansys/actions/pull/1442>`_


`10.3.5 <https://github.com/ansys/actions/releases/tag/v10.3.5>`_ - July 16, 2026
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Avoid breaking change fragment due to HTML comments
          - `#1356 <https://github.com/ansys/actions/pull/1356>`_

        * - Allow multi colon in pr title
          - `#1358 <https://github.com/ansys/actions/pull/1358>`_


`10.3.4 <https://github.com/ansys/actions/releases/tag/v10.3.4>`_ - July 10, 2026
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Improvements to hk-migrate-fork-pr
          - `#1402 <https://github.com/ansys/actions/pull/1402>`_


`10.3.3 <https://github.com/ansys/actions/releases/tag/v10.3.3>`_ - June 29, 2026
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Uv build rejecting builds when cache dir is enclosed
          - `#1387 <https://github.com/ansys/actions/pull/1387>`_


`10.3.2 <https://github.com/ansys/actions/releases/tag/v10.3.2>`_ - May 22, 2026
================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow skipping python setup
          - `#1310 <https://github.com/ansys/actions/pull/1310>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update input tomli-version default value to empty string
          - `#1325 <https://github.com/ansys/actions/pull/1325>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update local usage of check vulnerabilities
          - `#1313 <https://github.com/ansys/actions/pull/1313>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump fastcore from 1.12.44 to 1.12.45 in /hk-package-clean-except
          - `#1315 <https://github.com/ansys/actions/pull/1315>`_

        * - Bump fastcore from 1.12.44 to 1.12.45 in /hk-package-clean-untagged
          - `#1316 <https://github.com/ansys/actions/pull/1316>`_

        * - Bump fastcore from 1.12.45 to 1.12.47 in /hk-package-clean-except
          - `#1318 <https://github.com/ansys/actions/pull/1318>`_

        * - Bump fastcore from 1.12.45 to 1.12.47 in /hk-package-clean-untagged
          - `#1319 <https://github.com/ansys/actions/pull/1319>`_

        * - Bump fastcore from 1.12.47 to 1.13.0 in /hk-package-clean-except
          - `#1322 <https://github.com/ansys/actions/pull/1322>`_

        * - Bump fastcore from 1.12.47 to 1.13.0 in /hk-package-clean-untagged
          - `#1323 <https://github.com/ansys/actions/pull/1323>`_

        * - Bump the doc-related-actions group across 3 directories with 1 update
          - `#1324 <https://github.com/ansys/actions/pull/1324>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump Syft version into v1.43.0
          - `#1286 <https://github.com/ansys/actions/pull/1286>`_

        * - Ignoring cookiecutter from vale
          - `#1294 <https://github.com/ansys/actions/pull/1294>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Check-vulnerabilities to use sub process and avoid sys.argv manipulation
          - `#1262 <https://github.com/ansys/actions/pull/1262>`_


`10.3.1 <https://github.com/ansys/actions/releases/tag/v10.3.1>`_ - May 13, 2026
================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - If miktex is available then make use of it
          - `#1305 <https://github.com/ansys/actions/pull/1305>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#1290 <https://github.com/ansys/actions/pull/1290>`_

        * - Bump dependabot/fetch-metadata from 3.0.0 to 3.1.0 in /hk-automerge-prs in the must-be-assigned-actions group across 1 directory
          - `#1291 <https://github.com/ansys/actions/pull/1291>`_

        * - Update click requirement from <9,>=8.3.2 to >=8.3.3,<9 in /check-vulnerabilities
          - `#1295 <https://github.com/ansys/actions/pull/1295>`_

        * - Bump fastcore from 1.12.40 to 1.12.42 in /hk-package-clean-except
          - `#1296 <https://github.com/ansys/actions/pull/1296>`_

        * - Bump fastcore from 1.12.40 to 1.12.42 in /hk-package-clean-untagged
          - `#1297 <https://github.com/ansys/actions/pull/1297>`_

        * - Bump fastcore from 1.12.42 to 1.12.43 in /hk-package-clean-except
          - `#1299 <https://github.com/ansys/actions/pull/1299>`_

        * - Bump packaging from 26.1 to 26.2 in /hk-package-clean-except
          - `#1300 <https://github.com/ansys/actions/pull/1300>`_

        * - Bump fastcore from 1.12.42 to 1.12.43 in /hk-package-clean-untagged
          - `#1301 <https://github.com/ansys/actions/pull/1301>`_

        * - Bump packaging from 26.1 to 26.2 in /hk-package-clean-untagged
          - `#1302 <https://github.com/ansys/actions/pull/1302>`_

        * - Bump wcwidth from 0.6.0 to 0.7.0 in /check-licenses
          - `#1307 <https://github.com/ansys/actions/pull/1307>`_

        * - Bump fastcore from 1.12.43 to 1.12.44 in /hk-package-clean-except
          - `#1308 <https://github.com/ansys/actions/pull/1308>`_

        * - Bump fastcore from 1.12.43 to 1.12.44 in /hk-package-clean-untagged
          - `#1309 <https://github.com/ansys/actions/pull/1309>`_


`10.3.0 <https://github.com/ansys/actions/releases/tag/v10.3.0>`_ - April 29, 2026
==================================================================================

.. tab-set::


  .. tab-item:: Breaking

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Remove checkout opt-in option
          - `#1280 <https://github.com/ansys/actions/pull/1280>`_


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update license headers
          - `#1102 <https://github.com/ansys/actions/pull/1102>`_

        * - Check version match
          - `#1111 <https://github.com/ansys/actions/pull/1111>`_

        * - Update wheelhouse artifacts names
          - `#1112 <https://github.com/ansys/actions/pull/1112>`_

        * - Add breaking change section
          - `#1117 <https://github.com/ansys/actions/pull/1117>`_

        * - Use prek as pre-commit alternative
          - `#1156 <https://github.com/ansys/actions/pull/1156>`_

        * - \`hk-migrate-fork-pr\` action
          - `#1168 <https://github.com/ansys/actions/pull/1168>`_

        * - Order changelog tabs based on importance
          - `#1198 <https://github.com/ansys/actions/pull/1198>`_

        * - Add tag-repo action
          - `#1217 <https://github.com/ansys/actions/pull/1217>`_

        * - Sbom and wheelhouse filtering on GitHub release
          - `#1260 <https://github.com/ansys/actions/pull/1260>`_

        * - Use uv build when use-uv is true
          - `#1268 <https://github.com/ansys/actions/pull/1268>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Do not let uv create the virtual environment
          - `#1218 <https://github.com/ansys/actions/pull/1218>`_

        * - Do not delete changelog fragments on pre-release
          - `#1223 <https://github.com/ansys/actions/pull/1223>`_

        * - Empty whitelist files
          - `#1228 <https://github.com/ansys/actions/pull/1228>`_

        * - Install MiKTeX at user level
          - `#1233 <https://github.com/ansys/actions/pull/1233>`_

        * - Ouch decompression
          - `#1287 <https://github.com/ansys/actions/pull/1287>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Document minimum permissions required for each action
          - `#1167 <https://github.com/ansys/actions/pull/1167>`_

        * - Update \`\`CONTRIBUTORS.md\`\` with the latest contributors
          - `#1221 <https://github.com/ansys/actions/pull/1221>`_

        * - Documentation for v10.3
          - `#1283 <https://github.com/ansys/actions/pull/1283>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump fastcore from 1.12.11 to 1.12.12 in /hk-package-clean-except
          - `#1160 <https://github.com/ansys/actions/pull/1160>`_

        * - Bump fastcore from 1.12.11 to 1.12.12 in /hk-package-clean-untagged
          - `#1161 <https://github.com/ansys/actions/pull/1161>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#1162 <https://github.com/ansys/actions/pull/1162>`_, `#1230 <https://github.com/ansys/actions/pull/1230>`_, `#1253 <https://github.com/ansys/actions/pull/1253>`_

        * - Bump fastcore from 1.12.12 to 1.12.13 in /hk-package-clean-untagged
          - `#1165 <https://github.com/ansys/actions/pull/1165>`_

        * - Bump fastcore from 1.12.13 to 1.12.14 in /hk-package-clean-except
          - `#1170 <https://github.com/ansys/actions/pull/1170>`_

        * - Bump fastcore from 1.12.13 to 1.12.14 in /hk-package-clean-untagged
          - `#1171 <https://github.com/ansys/actions/pull/1171>`_

        * - Bump ansys-sphinx-theme from 1.7.0 to 1.7.1 in /requirements
          - `#1175 <https://github.com/ansys/actions/pull/1175>`_

        * - Bump fastcore from 1.12.14 to 1.12.15 in /hk-package-clean-except
          - `#1179 <https://github.com/ansys/actions/pull/1179>`_

        * - Bump fastcore from 1.12.14 to 1.12.15 in /hk-package-clean-untagged
          - `#1180 <https://github.com/ansys/actions/pull/1180>`_

        * - Bump fastcore from 1.12.15 to 1.12.16 in /hk-package-clean-except
          - `#1183 <https://github.com/ansys/actions/pull/1183>`_

        * - Bump fastcore from 1.12.15 to 1.12.16 in /hk-package-clean-untagged
          - `#1184 <https://github.com/ansys/actions/pull/1184>`_

        * - Bump fastcore from 1.12.16 to 1.12.18 in /hk-package-clean-except
          - `#1189 <https://github.com/ansys/actions/pull/1189>`_

        * - Bump fastcore from 1.12.16 to 1.12.18 in /hk-package-clean-untagged
          - `#1190 <https://github.com/ansys/actions/pull/1190>`_

        * - Bump the github-actions group across 6 directories with 1 update
          - `#1191 <https://github.com/ansys/actions/pull/1191>`_, `#1229 <https://github.com/ansys/actions/pull/1229>`_

        * - Bump ghapi from 1.0.10 to 1.0.13 in /hk-package-clean-except
          - `#1194 <https://github.com/ansys/actions/pull/1194>`_

        * - Bump fastcore from 1.12.18 to 1.12.22 in /hk-package-clean-except
          - `#1195 <https://github.com/ansys/actions/pull/1195>`_

        * - Bump fastcore from 1.12.18 to 1.12.22 in /hk-package-clean-untagged
          - `#1196 <https://github.com/ansys/actions/pull/1196>`_

        * - Bump the github-actions group across 7 directories with 2 updates
          - `#1200 <https://github.com/ansys/actions/pull/1200>`_, `#1278 <https://github.com/ansys/actions/pull/1278>`_

        * - Bump docker/login-action from 3.7.0 to 4.0.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1201 <https://github.com/ansys/actions/pull/1201>`_

        * - Bump docker/setup-qemu-action from 3.7.0 to 4.0.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1202 <https://github.com/ansys/actions/pull/1202>`_

        * - Bump fastcore from 1.12.22 to 1.12.23 in /hk-package-clean-except
          - `#1206 <https://github.com/ansys/actions/pull/1206>`_

        * - Bump fastcore from 1.12.22 to 1.12.23 in /hk-package-clean-untagged
          - `#1207 <https://github.com/ansys/actions/pull/1207>`_

        * - Bump tabulate from 0.9.0 to 0.10.0 in /requirements
          - `#1208 <https://github.com/ansys/actions/pull/1208>`_

        * - Bump fastcore from 1.12.23 to 1.12.24 in /hk-package-clean-except
          - `#1209 <https://github.com/ansys/actions/pull/1209>`_

        * - Bump fastcore from 1.12.23 to 1.12.24 in /hk-package-clean-untagged
          - `#1210 <https://github.com/ansys/actions/pull/1210>`_

        * - Bump pypa/cibuildwheel from 3.3.1 to 3.4.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1212 <https://github.com/ansys/actions/pull/1212>`_

        * - Bump pyvista/setup-headless-display-action from 4.2 to 4.3 in /.github/workflows in the must-be-assigned-actions group across 1 directory
          - `#1213 <https://github.com/ansys/actions/pull/1213>`_

        * - Bump vimtor/action-zip from 1.2 to 1.3
          - `#1220 <https://github.com/ansys/actions/pull/1220>`_

        * - Bump fastcore from 1.12.24 to 1.12.26 in /hk-package-clean-except
          - `#1224 <https://github.com/ansys/actions/pull/1224>`_

        * - Bump fastcore from 1.12.24 to 1.12.26 in /hk-package-clean-untagged
          - `#1225 <https://github.com/ansys/actions/pull/1225>`_

        * - Bump the release-related-actions group across 2 directories with 1 update
          - `#1231 <https://github.com/ansys/actions/pull/1231>`_, `#1279 <https://github.com/ansys/actions/pull/1279>`_

        * - Bump fastcore from 1.12.26 to 1.12.29 in /hk-package-clean-except
          - `#1238 <https://github.com/ansys/actions/pull/1238>`_

        * - Bump fastcore from 1.12.26 to 1.12.29 in /hk-package-clean-untagged
          - `#1239 <https://github.com/ansys/actions/pull/1239>`_

        * - Bump actions/cache from 5.0.3 to 5.0.4 in /_doc-build-windows in the github-actions group across 1 directory
          - `#1241 <https://github.com/ansys/actions/pull/1241>`_

        * - Bump fastcore from 1.12.29 to 1.12.31 in /hk-package-clean-except
          - `#1243 <https://github.com/ansys/actions/pull/1243>`_

        * - Bump fastcore from 1.12.29 to 1.12.31 in /hk-package-clean-untagged
          - `#1244 <https://github.com/ansys/actions/pull/1244>`_

        * - Bump pip-licenses from 5.5.1 to 5.5.5 in /check-licenses
          - `#1248 <https://github.com/ansys/actions/pull/1248>`_

        * - Bump fastcore from 1.12.31 to 1.12.33 in /hk-package-clean-except
          - `#1249 <https://github.com/ansys/actions/pull/1249>`_

        * - Bump fastcore from 1.12.31 to 1.12.33 in /hk-package-clean-untagged
          - `#1250 <https://github.com/ansys/actions/pull/1250>`_

        * - Bump pypa/gh-action-pypi-publish from 1.13.0 to 1.14.0 in /.github/workflows in the release-related-actions group across 1 directory
          - `#1254 <https://github.com/ansys/actions/pull/1254>`_

        * - Bump dependabot/fetch-metadata from 2.5.0 to 3.0.0 in /hk-automerge-prs in the must-be-assigned-actions group across 1 directory
          - `#1255 <https://github.com/ansys/actions/pull/1255>`_

        * - Bump fastcore from 1.12.33 to 1.12.34 in /hk-package-clean-except
          - `#1256 <https://github.com/ansys/actions/pull/1256>`_

        * - Bump fastcore from 1.12.33 to 1.12.34 in /hk-package-clean-untagged
          - `#1257 <https://github.com/ansys/actions/pull/1257>`_

        * - Bump docker/login-action from 4.0.0 to 4.1.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1258 <https://github.com/ansys/actions/pull/1258>`_

        * - Bump pypa/cibuildwheel from 3.4.0 to 3.4.1 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1259 <https://github.com/ansys/actions/pull/1259>`_

        * - Bump fastcore from 1.12.34 to 1.12.36 in /hk-package-clean-except
          - `#1263 <https://github.com/ansys/actions/pull/1263>`_

        * - Bump fastcore from 1.12.34 to 1.12.36 in /hk-package-clean-untagged
          - `#1264 <https://github.com/ansys/actions/pull/1264>`_

        * - Bump fastcore from 1.12.36 to 1.12.38 in /hk-package-clean-except
          - `#1266 <https://github.com/ansys/actions/pull/1266>`_

        * - Bump fastcore from 1.12.36 to 1.12.38 in /hk-package-clean-untagged
          - `#1267 <https://github.com/ansys/actions/pull/1267>`_

        * - Bump fastcore from 1.12.38 to 1.12.39 in /hk-package-clean-except
          - `#1270 <https://github.com/ansys/actions/pull/1270>`_

        * - Bump fastcore from 1.12.38 to 1.12.39 in /hk-package-clean-untagged
          - `#1271 <https://github.com/ansys/actions/pull/1271>`_

        * - Update safety requirement from <4,>=2.3 to >=3.7.0,<4 in /check-vulnerabilities
          - `#1272 <https://github.com/ansys/actions/pull/1272>`_

        * - Update click requirement from <9,>=7.0 to >=8.3.2,<9 in /check-vulnerabilities
          - `#1273 <https://github.com/ansys/actions/pull/1273>`_

        * - Update bandit requirement from <2,>=1.7 to >=1.9.4,<2 in /check-vulnerabilities
          - `#1274 <https://github.com/ansys/actions/pull/1274>`_

        * - Update pygithub requirement from <3,>=1.59 to >=2.9.1,<3 in /check-vulnerabilities
          - `#1275 <https://github.com/ansys/actions/pull/1275>`_

        * - Bump packaging from 26.0 to 26.1 in /hk-package-clean-except
          - `#1276 <https://github.com/ansys/actions/pull/1276>`_

        * - Bump packaging from 26.0 to 26.1 in /hk-package-clean-untagged
          - `#1277 <https://github.com/ansys/actions/pull/1277>`_

        * - Bump fastcore from 1.12.39 to 1.12.40 in /hk-package-clean-except
          - `#1284 <https://github.com/ansys/actions/pull/1284>`_

        * - Bump fastcore from 1.12.39 to 1.12.40 in /hk-package-clean-untagged
          - `#1285 <https://github.com/ansys/actions/pull/1285>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: update CHANGELOG for v10.2.0
          - `#1077 <https://github.com/ansys/actions/pull/1077>`_

        * - Bump main branch version
          - `#1078 <https://github.com/ansys/actions/pull/1078>`_

        * - Update CHANGELOG for v10.2.1
          - `#1084 <https://github.com/ansys/actions/pull/1084>`_

        * - Update CHANGELOG for v10.2.2
          - `#1086 <https://github.com/ansys/actions/pull/1086>`_

        * - Update CHANGELOG for v10.2.3
          - `#1092 <https://github.com/ansys/actions/pull/1092>`_

        * - Update pr workflow for pydpf-composites
          - `#1098 <https://github.com/ansys/actions/pull/1098>`_

        * - Adding license headers to Python files
          - `#1123 <https://github.com/ansys/actions/pull/1123>`_

        * - Add missing permission in doc-deploy-dev
          - `#1128 <https://github.com/ansys/actions/pull/1128>`_

        * - Update CHANGELOG for v10.2.4
          - `#1136 <https://github.com/ansys/actions/pull/1136>`_

        * - Update CHANGELOG for v10.2.5
          - `#1155 <https://github.com/ansys/actions/pull/1155>`_

        * - Use geometry latest images rather than fixing the usage of 25R2
          - `#1159 <https://github.com/ansys/actions/pull/1159>`_

        * - Revert to original pip licenses
          - `#1166 <https://github.com/ansys/actions/pull/1166>`_

        * - Update CHANGELOG for v10.2.6
          - `#1174 <https://github.com/ansys/actions/pull/1174>`_

        * - Update CHANGELOG for v10.2.7
          - `#1177 <https://github.com/ansys/actions/pull/1177>`_

        * - Update CHANGELOG for v10.2.8
          - `#1205 <https://github.com/ansys/actions/pull/1205>`_

        * - Update CHANGELOG for v10.2.9
          - `#1214 <https://github.com/ansys/actions/pull/1214>`_

        * - Setting fail-fast to false
          - `#1216 <https://github.com/ansys/actions/pull/1216>`_

        * - Update CHANGELOG for v10.2.10
          - `#1226 <https://github.com/ansys/actions/pull/1226>`_

        * - Deprecate the check-environment-approval action
          - `#1232 <https://github.com/ansys/actions/pull/1232>`_

        * - Update CHANGELOG for v10.2.11
          - `#1242 <https://github.com/ansys/actions/pull/1242>`_

        * - Update CHANGELOG for v10.2.12
          - `#1246 <https://github.com/ansys/actions/pull/1246>`_

        * - Revert check-environment-approval action deprecation
          - `#1251 <https://github.com/ansys/actions/pull/1251>`_

        * - Bump zizmor version
          - `#1252 <https://github.com/ansys/actions/pull/1252>`_

        * - Add type checking
          - `#1261 <https://github.com/ansys/actions/pull/1261>`_

        * - Add \`cmocean\` to whitelist
          - `#1282 <https://github.com/ansys/actions/pull/1282>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Clean up environment variables to use GH action path
          - `#1182 <https://github.com/ansys/actions/pull/1182>`_

        * - Switch \`doc-style\` and \`release-github\` actions to tomlkit from tomli
          - `#1234 <https://github.com/ansys/actions/pull/1234>`_

        * - Use actions/attest instead of actions/attest-build-provenance
          - `#1247 <https://github.com/ansys/actions/pull/1247>`_

        * - Doc deploy actions
          - `#1265 <https://github.com/ansys/actions/pull/1265>`_


`10.2.12 <https://github.com/ansys/actions/releases/tag/v10.2.12>`_ - March 30, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Migrate to using \`\`.safety-ignore.yml\`\` file
          - `#1215 <https://github.com/ansys/actions/pull/1215>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update migration guide for v10.2.12 patch
          - `#1245 <https://github.com/ansys/actions/pull/1245>`_


`10.2.11 <https://github.com/ansys/actions/releases/tag/v10.2.11>`_ - March 27, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Release-github option to control PDF/HTML doc upload
          - `#1236 <https://github.com/ansys/actions/pull/1236>`_


`10.2.10 <https://github.com/ansys/actions/releases/tag/v10.2.10>`_ - March 24, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Use token input consistently
          - `#1222 <https://github.com/ansys/actions/pull/1222>`_


`10.2.9 <https://github.com/ansys/actions/releases/tag/v10.2.9>`_ - March 17, 2026
==================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump packaging from 25.0 to 26.0 in /hk-package-clean-untagged
          - `#1143 <https://github.com/ansys/actions/pull/1143>`_

        * - Bump actions/cache from 5.0.2 to 5.0.3 in /_doc-build-windows in the github-actions group across 1 directory
          - `#1157 <https://github.com/ansys/actions/pull/1157>`_

        * - Bump ansys-sphinx-theme from 1.7.1 to 1.7.2 in /requirements
          - `#1187 <https://github.com/ansys/actions/pull/1187>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Remove \`\`Quarto\`\` version restriction from docs build
          - `#1188 <https://github.com/ansys/actions/pull/1188>`_

        * - Change errata-ai for vale-cli org name (URGENT FIX)
          - `#1211 <https://github.com/ansys/actions/pull/1211>`_


`10.2.8 <https://github.com/ansys/actions/releases/tag/v10.2.8>`_ - March 11, 2026
==================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Tox implementation
          - `#1163 <https://github.com/ansys/actions/pull/1163>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update zizmor version in documentation
          - `#1113 <https://github.com/ansys/actions/pull/1113>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow pre-releases as first ever documentation release
          - `#1199 <https://github.com/ansys/actions/pull/1199>`_


`10.2.7 <https://github.com/ansys/actions/releases/tag/v10.2.7>`_ - February 27, 2026
=====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Label parsing issue
          - `#1176 <https://github.com/ansys/actions/pull/1176>`_


`10.2.6 <https://github.com/ansys/actions/releases/tag/v10.2.6>`_ - February 24, 2026
=====================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Reporter is defined based on the event
          - `#1158 <https://github.com/ansys/actions/pull/1158>`_

        * - Make the token optional
          - `#1172 <https://github.com/ansys/actions/pull/1172>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Check vulnerability to correctly fail on bandit / safety issue
          - `#1169 <https://github.com/ansys/actions/pull/1169>`_


`10.2.5 <https://github.com/ansys/actions/releases/tag/v10.2.5>`_ - February 09, 2026
=====================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update the \`\`check-vulnerabilities\`\` action to use on \"pure documentation\" projects
          - `#1107 <https://github.com/ansys/actions/pull/1107>`_

        * - Allowing regex on tags passed (simplify expressions)
          - `#1118 <https://github.com/ansys/actions/pull/1118>`_

        * - Migrate hk-package-* scripts to python-utils folder
          - `#1122 <https://github.com/ansys/actions/pull/1122>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump sphinx from 8.2.3 to 9.0.1 in /requirements
          - `#1091 <https://github.com/ansys/actions/pull/1091>`_

        * - Bump the github-actions group across 18 directories with 1 update
          - `#1093 <https://github.com/ansys/actions/pull/1093>`_, `#1121 <https://github.com/ansys/actions/pull/1121>`_

        * - Bump ansys-sphinx-theme from 1.6.3 to 1.6.4 in /requirements
          - `#1094 <https://github.com/ansys/actions/pull/1094>`_

        * - Bump the release-related-actions group across 2 directories with 1 update
          - `#1095 <https://github.com/ansys/actions/pull/1095>`_

        * - Bump the github-actions group across 12 directories with 3 updates
          - `#1096 <https://github.com/ansys/actions/pull/1096>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#1097 <https://github.com/ansys/actions/pull/1097>`_

        * - Bump dependabot/fetch-metadata from 2.4.0 to 2.5.0 in /hk-automerge-prs in the must-be-assigned-actions group across 1 directory
          - `#1101 <https://github.com/ansys/actions/pull/1101>`_

        * - Bump the build-related-actions group across 3 directories with 2 updates
          - `#1110 <https://github.com/ansys/actions/pull/1110>`_

        * - Bump ghapi from 1.0.9 to 1.0.10 in /hk-package-clean-except
          - `#1130 <https://github.com/ansys/actions/pull/1130>`_

        * - Bump ghapi from 1.0.9 to 1.0.10 in /hk-package-clean-untagged
          - `#1131 <https://github.com/ansys/actions/pull/1131>`_

        * - Bump sphinx-design from 0.6.1 to 0.7.0 in /requirements
          - `#1132 <https://github.com/ansys/actions/pull/1132>`_

        * - Bump ansys-sphinx-theme from 1.6.4 to 1.7.0 in /requirements
          - `#1140 <https://github.com/ansys/actions/pull/1140>`_

        * - Bump packaging from 25.0 to 26.0 in /hk-package-clean-except
          - `#1142 <https://github.com/ansys/actions/pull/1142>`_

        * - Bump sphinx from 9.0.1 to 9.1.0 in /requirements
          - `#1144 <https://github.com/ansys/actions/pull/1144>`_

        * - Bump fastcore from 1.12.4 to 1.12.6 in /hk-package-clean-except
          - `#1146 <https://github.com/ansys/actions/pull/1146>`_

        * - Bump fastcore from 1.12.5 to 1.12.6 in /hk-package-clean-untagged
          - `#1147 <https://github.com/ansys/actions/pull/1147>`_

        * - Bump the github-actions group across 3 directories with 2 updates
          - `#1148 <https://github.com/ansys/actions/pull/1148>`_

        * - Bump jbergstroem/hadolint-gh-action from 1.13.0 to 1.15.0 in /docker-style in the style-related-actions group across 1 directory
          - `#1149 <https://github.com/ansys/actions/pull/1149>`_

        * - Bump docker/login-action from 3.6.0 to 3.7.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1150 <https://github.com/ansys/actions/pull/1150>`_

        * - Bump fastcore from 1.12.6 to 1.12.10 in /hk-package-clean-except
          - `#1151 <https://github.com/ansys/actions/pull/1151>`_

        * - Bump fastcore from 1.12.6 to 1.12.10 in /hk-package-clean-untagged
          - `#1152 <https://github.com/ansys/actions/pull/1152>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Fix typo in the note related to zizmor summary.
          - `#1099 <https://github.com/ansys/actions/pull/1099>`_

        * - Update \`doc-deploy-pr\` example file
          - `#1108 <https://github.com/ansys/actions/pull/1108>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Hk-* actions migrated to using requirements file
          - `#1116 <https://github.com/ansys/actions/pull/1116>`_

        * - Wrong mode when opening file to handle missing towncrier type
          - `#1125 <https://github.com/ansys/actions/pull/1125>`_

        * - Ignoring Safety vulnerability 83150
          - `#1135 <https://github.com/ansys/actions/pull/1135>`_


`10.2.4 <https://github.com/ansys/actions/releases/tag/v10.2.4>`_ - January 27, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Upload artifacts even if failure happens before (when requested)
          - `#1134 <https://github.com/ansys/actions/pull/1134>`_


`10.2.4 <https://github.com/ansys/actions/releases/tag/v10.2.4>`_ - December 09, 2025
=====================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump actions/setup-python from 6.0.0 to 6.1.0 in /_setup-python in the github-actions group across 1 directory
          - `#1081 <https://github.com/ansys/actions/pull/1081>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#1082 <https://github.com/ansys/actions/pull/1082>`_

        * - Bump quarto-dev/quarto-actions from 2.1.9 to 2.2.0 in /_doc-build-linux
          - `#1083 <https://github.com/ansys/actions/pull/1083>`_


`10.2.2 <https://github.com/ansys/actions/releases/tag/v10.2.2>`_ - December 03, 2025
=====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Changelog fragment content issue
          - `#1085 <https://github.com/ansys/actions/pull/1085>`_


`10.2.1 <https://github.com/ansys/actions/releases/tag/v10.2.1>`_ - December 03, 2025
=====================================================================================

.. tab-set::


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Ci: fix if statement logic in doc-changelog
          - `#1080 <https://github.com/ansys/actions/pull/1080>`_


`10.2.0 <https://github.com/ansys/actions/releases/tag/v10.2.0>`_ - December 02, 2025
=====================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - check actions security action
          - `#725 <https://github.com/ansys/actions/pull/725>`_

        * - uv as default package manager
          - `#754 <https://github.com/ansys/actions/pull/754>`_

        * - check environment approval
          - `#776 <https://github.com/ansys/actions/pull/776>`_

        * - add compatibility with dependency groups
          - `#794 <https://github.com/ansys/actions/pull/794>`_

        * - pr documentation deployment and cleanup
          - `#799 <https://github.com/ansys/actions/pull/799>`_

        * - allow to specify working-directory
          - `#820 <https://github.com/ansys/actions/pull/820>`_

        * - option for maximum number of pr doc deployment
          - `#823 <https://github.com/ansys/actions/pull/823>`_

        * - ensure matching and metadata version
          - `#833 <https://github.com/ansys/actions/pull/833>`_

        * - add SBOM to wheelhouse action
          - `#834 <https://github.com/ansys/actions/pull/834>`_

        * - change branch naming in changelog action
          - `#837 <https://github.com/ansys/actions/pull/837>`_

        * - Support specification of ``bandit`` configuration file in check-vulnerabilities action
          - `#838 <https://github.com/ansys/actions/pull/838>`_

        * - capitalize fragments
          - `#852 <https://github.com/ansys/actions/pull/852>`_

        * - Prepend link to migration guide in github release notes
          - `#860 <https://github.com/ansys/actions/pull/860>`_

        * - Implementing basic smoke test for import
          - `#866 <https://github.com/ansys/actions/pull/866>`_

        * - Update project version
          - `#878 <https://github.com/ansys/actions/pull/878>`_

        * - Update git ls-remote
          - `#924 <https://github.com/ansys/actions/pull/924>`_

        * - Support pre-releases
          - `#925 <https://github.com/ansys/actions/pull/925>`_

        * - Strengthen testing
          - `#929 <https://github.com/ansys/actions/pull/929>`_

        * - Add opt-in inputs to fetch full git history & tags for versioning
          - `#1024 <https://github.com/ansys/actions/pull/1024>`_

        * - Fall back to inputs.token for PACKAGE_DELETION_TOKEN
          - `#1035 <https://github.com/ansys/actions/pull/1035>`_

        * - Improve-doc-deploy-pr
          - `#1045 <https://github.com/ansys/actions/pull/1045>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - bump actions/download-artifact from 4.1.9 to 4.2.1 in the github-actions group
          - `#770 <https://github.com/ansys/actions/pull/770>`_

        * - update action-gh-release
          - `#777 <https://github.com/ansys/actions/pull/777>`_

        * - bump softprops/action-gh-release from 2.2.1 to 2.2.2 in the release-related-actions group
          - `#786 <https://github.com/ansys/actions/pull/786>`_

        * - bump actions/download-artifact from 4.2.1 to 4.3.0 in the github-actions group
          - `#795 <https://github.com/ansys/actions/pull/795>`_

        * - update pygithub requirement from <2,>=1.59 to >=1.59,<3 in /check-vulnerabilities
          - `#842 <https://github.com/ansys/actions/pull/842>`_

        * - bump awalsh128/cache-apt-pkgs-action from 1.4.3 to 1.5.0 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#845 <https://github.com/ansys/actions/pull/845>`_

        * - Bump the build-related-actions group across 1 directory with 2 updates
          - `#846 <https://github.com/ansys/actions/pull/846>`_, `#1063 <https://github.com/ansys/actions/pull/1063>`_

        * - bump softprops/action-gh-release from 2.2.1 to 2.2.2 in /release-github in the release-related-actions group across 1 directory
          - `#847 <https://github.com/ansys/actions/pull/847>`_

        * - bump dependabot/fetch-metadata from 2.3.0 to 2.4.0 in /hk-automerge-prs in the must-be-assigned-actions group across 1 directory
          - `#848 <https://github.com/ansys/actions/pull/848>`_

        * - bump the github-actions group across 11 directories with 4 updates
          - `#849 <https://github.com/ansys/actions/pull/849>`_

        * - Downgrade awalsh128/cache-apt-pkgs-action due to errors
          - `#856 <https://github.com/ansys/actions/pull/856>`_

        * - Bump the github-actions group across 1 directory with 2 updates
          - `#863 <https://github.com/ansys/actions/pull/863>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#865 <https://github.com/ansys/actions/pull/865>`_, `#914 <https://github.com/ansys/actions/pull/914>`_, `#1054 <https://github.com/ansys/actions/pull/1054>`_

        * - Bump the github-actions group across 2 directories with 1 update
          - `#910 <https://github.com/ansys/actions/pull/910>`_

        * - Bump pypa/cibuildwheel from 2.23.3 to 3.0.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#911 <https://github.com/ansys/actions/pull/911>`_

        * - Bump awalsh128/cache-apt-pkgs-action from 1.4.3 to 1.5.1 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#927 <https://github.com/ansys/actions/pull/927>`_

        * - Bump pypa/cibuildwheel from 3.0.0 to 3.0.1 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#928 <https://github.com/ansys/actions/pull/928>`_

        * - Bump the github-actions group across 5 directories with 2 updates
          - `#957 <https://github.com/ansys/actions/pull/957>`_

        * - Bump awalsh128/cache-apt-pkgs-action from 1.5.1 to 1.5.3 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#958 <https://github.com/ansys/actions/pull/958>`_

        * - Bump pypa/cibuildwheel from 3.0.1 to 3.1.4 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#966 <https://github.com/ansys/actions/pull/966>`_

        * - Bump pyyaml from 6.0.2 to 6.0.3 in /requirements
          - `#1023 <https://github.com/ansys/actions/pull/1023>`_

        * - Bump actions/cache from 4.2.4 to 4.3.0 in /_doc-build-windows in the github-actions group across 1 directory
          - `#1028 <https://github.com/ansys/actions/pull/1028>`_

        * - Bump pypa/cibuildwheel from 3.1.4 to 3.2.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1029 <https://github.com/ansys/actions/pull/1029>`_

        * - Bump ansys-sphinx-theme from 1.3.3 to 1.6.3 in /requirements
          - `#1031 <https://github.com/ansys/actions/pull/1031>`_

        * - Bump the doc-related-actions group across 4 directories with 2 updates
          - `#1033 <https://github.com/ansys/actions/pull/1033>`_

        * - Bump peter-evans/find-comment from 3.1.0 to 4.0.0 in /_pr-doc-deployment in the must-be-assigned-actions group across 1 directory
          - `#1034 <https://github.com/ansys/actions/pull/1034>`_

        * - Bump docker/login-action from 3.4.0 to 3.6.0 in /.github/workflows in the test-related-actions group across 1 directory
          - `#1039 <https://github.com/ansys/actions/pull/1039>`_

        * - Bump the github-actions group across 1 directory with 3 updates
          - `#1040 <https://github.com/ansys/actions/pull/1040>`_

        * - Bump pypa/cibuildwheel from 3.2.0 to 3.2.1 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#1041 <https://github.com/ansys/actions/pull/1041>`_

        * - Bump the release-related-actions group across 2 directories with 1 update
          - `#1042 <https://github.com/ansys/actions/pull/1042>`_

        * - Bump the github-actions group across 12 directories with 2 updates
          - `#1053 <https://github.com/ansys/actions/pull/1053>`_

        * - Bump the github-actions group across 18 directories with 1 update
          - `#1069 <https://github.com/ansys/actions/pull/1069>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update documentation for v10 release
          - `#828 <https://github.com/ansys/actions/pull/828>`_

        * - Add sbom files in github release note
          - `#912 <https://github.com/ansys/actions/pull/912>`_

        * - Use single quotes for literal in github action expression
          - `#918 <https://github.com/ansys/actions/pull/918>`_

        * - Update ``contributors.md`` with the latest contributors
          - `#923 <https://github.com/ansys/actions/pull/923>`_

        * - Updating parameter documentation
          - `#1027 <https://github.com/ansys/actions/pull/1027>`_

        * - Fix typo in \`\`vulnerability-actions/index.rst\`\`
          - `#1030 <https://github.com/ansys/actions/pull/1030>`_

        * - Update guidelines to report vulnerabilities
          - `#1043 <https://github.com/ansys/actions/pull/1043>`_

        * - Provide extra hint on enabling artifact attestation notes in \`\`ansys/actions/release-github\`\`
          - `#1044 <https://github.com/ansys/actions/pull/1044>`_

        * - Clarify the behaviour of \`hk-package-clean-except\` action
          - `#1058 <https://github.com/ansys/actions/pull/1058>`_

        * - Docs: update migration guide
          - `#1076 <https://github.com/ansys/actions/pull/1076>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - environment variable is missing after ``zizmor`` refactor
          - `#796 <https://github.com/ansys/actions/pull/796>`_

        * - ci_cd_release action
          - `#800 <https://github.com/ansys/actions/pull/800>`_

        * - install from poetry.lock if present
          - `#805 <https://github.com/ansys/actions/pull/805>`_

        * - remove marshmallow dependency limit
          - `#806 <https://github.com/ansys/actions/pull/806>`_

        * - allow to specify working directory
          - `#807 <https://github.com/ansys/actions/pull/807>`_

        * - avoid using pip cache with uv
          - `#811 <https://github.com/ansys/actions/pull/811>`_

        * - properly use poetry wheelhouse
          - `#817 <https://github.com/ansys/actions/pull/817>`_

        * - remove JSON builds
          - `#818 <https://github.com/ansys/actions/pull/818>`_

        * - build wheelhouse with poetry
          - `#826 <https://github.com/ansys/actions/pull/826>`_

        * - documentation
          - `#827 <https://github.com/ansys/actions/pull/827>`_

        * - input parameter generate-release-notes in release-github
          - `#832 <https://github.com/ansys/actions/pull/832>`_

        * - update to latest version
          - `#839 <https://github.com/ansys/actions/pull/839>`_

        * - discovery of artifacts in release-github
          - `#840 <https://github.com/ansys/actions/pull/840>`_

        * - default value for prune-uv-cache
          - `#850 <https://github.com/ansys/actions/pull/850>`_

        * - Housekeeping package clean actions
          - `#855 <https://github.com/ansys/actions/pull/855>`_

        * - Release-github python setup and sbom pattern
          - `#871 <https://github.com/ansys/actions/pull/871>`_

        * - Create a virtual environment in the changelog deployment action
          - `#872 <https://github.com/ansys/actions/pull/872>`_

        * - Install packages at system level
          - `#873 <https://github.com/ansys/actions/pull/873>`_

        * - Remove the usage of uv for doc-deploy-changelog
          - `#874 <https://github.com/ansys/actions/pull/874>`_

        * - Smoke test for poetry projects in editable mode
          - `#875 <https://github.com/ansys/actions/pull/875>`_

        * - Remove depreciated `pymeilisearch` options
          - `#913 <https://github.com/ansys/actions/pull/913>`_

        * - Correct deleted branch references
          - `#943 <https://github.com/ansys/actions/pull/943>`_

        * - Remove unnecessary tag and date from release notes
          - `#948 <https://github.com/ansys/actions/pull/948>`_

        * - Dependabot security alert
          - `#951 <https://github.com/ansys/actions/pull/951>`_

        * - ``check_vulnerabilities`` script for private repositories
          - `#955 <https://github.com/ansys/actions/pull/955>`_

        * - Correct spelling and improve description for changelog category determination
          - `#961 <https://github.com/ansys/actions/pull/961>`_

        * - Correct ci_cd_pr.yml configuration
          - `#969 <https://github.com/ansys/actions/pull/969>`_

        * - Issues causing release failure
          - `#977 <https://github.com/ansys/actions/pull/977>`_

        * - Alignment of inputs passed to check-licenses from wheelhouse build
          - `#1055 <https://github.com/ansys/actions/pull/1055>`_

        * - Add a comment when pr documentation is removed
          - `#1064 <https://github.com/ansys/actions/pull/1064>`_

        * - Avoid rendering empty artifact attestation
          - `#1065 <https://github.com/ansys/actions/pull/1065>`_

        * - Pyansys-geometry doc-build test
          - `#1067 <https://github.com/ansys/actions/pull/1067>`_

        * - Dependabot coverage job
          - `#1072 <https://github.com/ansys/actions/pull/1072>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - update CHANGELOG for v9.0.0
          - `#768 <https://github.com/ansys/actions/pull/768>`_

        * - update CHANGELOG for v9.0.1
          - `#772 <https://github.com/ansys/actions/pull/772>`_

        * - rewrite dependabot checks
          - `#774 <https://github.com/ansys/actions/pull/774>`_

        * - update CHANGELOG for v9.0.2
          - `#775 <https://github.com/ansys/actions/pull/775>`_

        * - update CHANGELOG for v9.0.3
          - `#781 <https://github.com/ansys/actions/pull/781>`_

        * - update CHANGELOG for v9.0.6
          - `#785 <https://github.com/ansys/actions/pull/785>`_

        * - update CHANGELOG for v9.0.7
          - `#792 <https://github.com/ansys/actions/pull/792>`_

        * - update CHANGELOG for v9.0.8
          - `#801 <https://github.com/ansys/actions/pull/801>`_

        * - use ansys/actions/doc-deploy-pr
          - `#802 <https://github.com/ansys/actions/pull/802>`_

        * - update uv settings
          - `#825 <https://github.com/ansys/actions/pull/825>`_

        * - remove deprecated line
          - `#830 <https://github.com/ansys/actions/pull/830>`_

        * - update dependabot inputs to match groups
          - `#841 <https://github.com/ansys/actions/pull/841>`_

        * - Update changelog for v9.0.12
          - `#854 <https://github.com/ansys/actions/pull/854>`_

        * - Improve smoke tests handling
          - `#861 <https://github.com/ansys/actions/pull/861>`_

        * - Add sbom artifacts to github release
          - `#862 <https://github.com/ansys/actions/pull/862>`_

        * - Update changelog for v9.0.13
          - `#869 <https://github.com/ansys/actions/pull/869>`_

        * - Update changelog for v10.0.4
          - `#877 <https://github.com/ansys/actions/pull/877>`_

        * - Update changelog for v10.0.5
          - `#881 <https://github.com/ansys/actions/pull/881>`_

        * - Update changelog for v10.0.6
          - `#885 <https://github.com/ansys/actions/pull/885>`_

        * - Update changelog for v10.0.7
          - `#889 <https://github.com/ansys/actions/pull/889>`_

        * - Update changelog for v10.0.8
          - `#891 <https://github.com/ansys/actions/pull/891>`_

        * - Update changelog for v10.0.9
          - `#899 <https://github.com/ansys/actions/pull/899>`_

        * - Update changelog for v10.0.10
          - `#904 <https://github.com/ansys/actions/pull/904>`_

        * - Update changelog for v10.0.11
          - `#909 <https://github.com/ansys/actions/pull/909>`_

        * - Use dependabot cooldown for pip and github actions
          - `#915 <https://github.com/ansys/actions/pull/915>`_

        * - Update changelog for v10.0.12
          - `#917 <https://github.com/ansys/actions/pull/917>`_

        * - Update CHANGELOG for v10.0.13
          - `#936 <https://github.com/ansys/actions/pull/936>`_

        * - Update ci_cd_night workflow
          - `#947 <https://github.com/ansys/actions/pull/947>`_

        * - Update CHANGELOG for v10.0.14
          - `#950 <https://github.com/ansys/actions/pull/950>`_

        * - Ensure manual approval on pr workflows
          - `#960 <https://github.com/ansys/actions/pull/960>`_

        * - Bump zizmor version
          - `#967 <https://github.com/ansys/actions/pull/967>`_

        * - Update CHANGELOG for v10.0.15
          - `#973 <https://github.com/ansys/actions/pull/973>`_

        * - Update CHANGELOG for v10.0.16
          - `#980 <https://github.com/ansys/actions/pull/980>`_

        * - Update CHANGELOG for v10.0.17
          - `#984 <https://github.com/ansys/actions/pull/984>`_

        * - Update CHANGELOG for v10.0.19
          - `#987 <https://github.com/ansys/actions/pull/987>`_

        * - Update CHANGELOG for v10.0.20
          - `#990 <https://github.com/ansys/actions/pull/990>`_

        * - Update CHANGELOG for v10.1.0rc0
          - `#997 <https://github.com/ansys/actions/pull/997>`_

        * - Update CHANGELOG for v10.1.1
          - `#1004 <https://github.com/ansys/actions/pull/1004>`_

        * - Update CHANGELOG for v10.1.2
          - `#1008 <https://github.com/ansys/actions/pull/1008>`_

        * - Update CHANGELOG for v10.1.3
          - `#1013 <https://github.com/ansys/actions/pull/1013>`_

        * - Bump zizmor version to 1.16.0
          - `#1016 <https://github.com/ansys/actions/pull/1016>`_

        * - Update CHANGELOG for v10.1.4
          - `#1022 <https://github.com/ansys/actions/pull/1022>`_

        * - Fix geometry runs
          - `#1025 <https://github.com/ansys/actions/pull/1025>`_

        * - Fix dependabot settings
          - `#1037 <https://github.com/ansys/actions/pull/1037>`_

        * - Update CHANGELOG for v10.1.5
          - `#1049 <https://github.com/ansys/actions/pull/1049>`_

        * - Add job to check dependabot configuration coverage
          - `#1056 <https://github.com/ansys/actions/pull/1056>`_

        * - Update missing or outdated files
          - `#1071 <https://github.com/ansys/actions/pull/1071>`_

        * - Updating dependabot.yml with missing actions
          - `#1074 <https://github.com/ansys/actions/pull/1074>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow to mix dependency groups and optional targets
          - `#836 <https://github.com/ansys/actions/pull/836>`_

        * - Remove unnecessary echo
          - `#905 <https://github.com/ansys/actions/pull/905>`_

        * - Refactor: \`use-pull-request-title\` instead of \`use-conventional-commits\`
          - `#962 <https://github.com/ansys/actions/pull/962>`_

        * - Update rolling release
          - `#974 <https://github.com/ansys/actions/pull/974>`_


  .. tab-item:: Test

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update external package tests
          - `#1032 <https://github.com/ansys/actions/pull/1032>`_


`10.1.5 <https://github.com/ansys/actions/releases/tag/v10.1.5>`_ - October 31, 2025
====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Check-licenses in build-wheelhouse
          - `#1046 <https://github.com/ansys/actions/pull/1046>`_


`10.1.4 <https://github.com/ansys/actions/releases/tag/v10.1.4>`_ - October 01, 2025
====================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump actions/setup-python from 5.6.0 to 6.0.0 in /_setup-python in the github-actions group across 1 directory
          - `#1000 <https://github.com/ansys/actions/pull/1000>`_

        * - Bump jbergstroem/hadolint-gh-action from 1.12.2 to 1.13.0 in /docker-style in the style-related-actions group across 1 directory
          - `#1001 <https://github.com/ansys/actions/pull/1001>`_

        * - Bump softprops/action-gh-release from 2.3.2 to 2.3.3 in /release-github in the release-related-actions group across 1 directory
          - `#1002 <https://github.com/ansys/actions/pull/1002>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Improve actions security documentation
          - `#1018 <https://github.com/ansys/actions/pull/1018>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow script to run on Windows
          - `#1014 <https://github.com/ansys/actions/pull/1014>`_

        * - Add always() condition to the last step of check-actions-security
          - `#1020 <https://github.com/ansys/actions/pull/1020>`_

        * - Doc build on windows for poetry projects
          - `#1021 <https://github.com/ansys/actions/pull/1021>`_


`10.1.3 <https://github.com/ansys/actions/releases/tag/v10.1.3>`_ - September 29, 2025
======================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - GitHub command-line tool command in ansys/release-github
          - `#1012 <https://github.com/ansys/actions/pull/1012>`_


`10.1.2 <https://github.com/ansys/actions/releases/tag/v10.1.2>`_ - September 23, 2025
======================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update check-actions-security action documentation
          - `#1007 <https://github.com/ansys/actions/pull/1007>`_


`10.1.1 <https://github.com/ansys/actions/releases/tag/v10.1.1>`_ - September 17, 2025
======================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Improve migration guide
          - `#1003 <https://github.com/ansys/actions/pull/1003>`_


`10.1.0 <https://github.com/ansys/actions/releases/tag/v10.1.0>`_ - September 11, 2025
============================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Improve check actions security
          - `#968 <https://github.com/ansys/actions/pull/968>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump the github-actions group across 15 directories with 2 updates
          - `#965 <https://github.com/ansys/actions/pull/965>`_

        * - Bump the github-actions group across 2 directories with 1 update
          - `#993 <https://github.com/ansys/actions/pull/993>`_

        * - Bump amannn/action-semantic-pull-request from 5.5.3 to 6.1.1 in /check-pr-title in the style-related-actions group across 1 directory
          - `#994 <https://github.com/ansys/actions/pull/994>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#995 <https://github.com/ansys/actions/pull/995>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update zizmor documentation
          - `#992 <https://github.com/ansys/actions/pull/992>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Pin twine to <6.2.0 and bump pypa action
          - `#983 <https://github.com/ansys/actions/pull/983>`_

        * - Pin twine correctly
          - `#988 <https://github.com/ansys/actions/pull/988>`_

        * - Wrong identifier in python block
          - `#996 <https://github.com/ansys/actions/pull/996>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Remove transient dependency pin
          - `#979 <https://github.com/ansys/actions/pull/979>`_


  .. tab-item:: Test

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Add more pre-release tests
          - `#986 <https://github.com/ansys/actions/pull/986>`_


`10.1.0a0 <https://github.com/ansys/actions/releases/tag/v10.1.0a0>`_ - September 01, 2025
==========================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - check actions security action
          - `#725 <https://github.com/ansys/actions/pull/725>`_

        * - uv as default package manager
          - `#754 <https://github.com/ansys/actions/pull/754>`_

        * - check environment approval
          - `#776 <https://github.com/ansys/actions/pull/776>`_

        * - add compatibility with dependency groups
          - `#794 <https://github.com/ansys/actions/pull/794>`_

        * - pr documentation deployment and cleanup
          - `#799 <https://github.com/ansys/actions/pull/799>`_

        * - allow to specify working-directory
          - `#820 <https://github.com/ansys/actions/pull/820>`_

        * - option for maximum number of pr doc deployment
          - `#823 <https://github.com/ansys/actions/pull/823>`_

        * - ensure matching and metadata version
          - `#833 <https://github.com/ansys/actions/pull/833>`_

        * - add SBOM to wheelhouse action
          - `#834 <https://github.com/ansys/actions/pull/834>`_

        * - change branch naming in changelog action
          - `#837 <https://github.com/ansys/actions/pull/837>`_

        * - Support specification of ``bandit`` configuration file in check-vulnerabilities action
          - `#838 <https://github.com/ansys/actions/pull/838>`_

        * - capitalize fragments
          - `#852 <https://github.com/ansys/actions/pull/852>`_

        * - Prepend link to migration guide in github release notes
          - `#860 <https://github.com/ansys/actions/pull/860>`_

        * - Implementing basic smoke test for import
          - `#866 <https://github.com/ansys/actions/pull/866>`_

        * - Update project version
          - `#878 <https://github.com/ansys/actions/pull/878>`_

        * - Update git ls-remote
          - `#924 <https://github.com/ansys/actions/pull/924>`_

        * - Support pre-releases
          - `#925 <https://github.com/ansys/actions/pull/925>`_

        * - Strengthen testing
          - `#929 <https://github.com/ansys/actions/pull/929>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - bump actions/download-artifact from 4.1.9 to 4.2.1 in the github-actions group
          - `#770 <https://github.com/ansys/actions/pull/770>`_

        * - update action-gh-release
          - `#777 <https://github.com/ansys/actions/pull/777>`_

        * - bump softprops/action-gh-release from 2.2.1 to 2.2.2 in the release-related-actions group
          - `#786 <https://github.com/ansys/actions/pull/786>`_

        * - bump actions/download-artifact from 4.2.1 to 4.3.0 in the github-actions group
          - `#795 <https://github.com/ansys/actions/pull/795>`_

        * - update pygithub requirement from <2,>=1.59 to >=1.59,<3 in /check-vulnerabilities
          - `#842 <https://github.com/ansys/actions/pull/842>`_

        * - bump awalsh128/cache-apt-pkgs-action from 1.4.3 to 1.5.0 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#845 <https://github.com/ansys/actions/pull/845>`_

        * - Bump the build-related-actions group across 1 directory with 2 updates
          - `#846 <https://github.com/ansys/actions/pull/846>`_

        * - bump softprops/action-gh-release from 2.2.1 to 2.2.2 in /release-github in the release-related-actions group across 1 directory
          - `#847 <https://github.com/ansys/actions/pull/847>`_

        * - bump dependabot/fetch-metadata from 2.3.0 to 2.4.0 in /hk-automerge-prs in the must-be-assigned-actions group across 1 directory
          - `#848 <https://github.com/ansys/actions/pull/848>`_

        * - bump the github-actions group across 11 directories with 4 updates
          - `#849 <https://github.com/ansys/actions/pull/849>`_

        * - Downgrade awalsh128/cache-apt-pkgs-action due to errors
          - `#856 <https://github.com/ansys/actions/pull/856>`_

        * - Bump the github-actions group across 1 directory with 2 updates
          - `#863 <https://github.com/ansys/actions/pull/863>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#865 <https://github.com/ansys/actions/pull/865>`_, `#914 <https://github.com/ansys/actions/pull/914>`_

        * - Bump the github-actions group across 2 directories with 1 update
          - `#910 <https://github.com/ansys/actions/pull/910>`_

        * - Bump pypa/cibuildwheel from 2.23.3 to 3.0.0 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#911 <https://github.com/ansys/actions/pull/911>`_

        * - Bump awalsh128/cache-apt-pkgs-action from 1.4.3 to 1.5.1 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#927 <https://github.com/ansys/actions/pull/927>`_

        * - Bump pypa/cibuildwheel from 3.0.0 to 3.0.1 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#928 <https://github.com/ansys/actions/pull/928>`_

        * - Bump the github-actions group across 5 directories with 2 updates
          - `#957 <https://github.com/ansys/actions/pull/957>`_

        * - Bump awalsh128/cache-apt-pkgs-action from 1.5.1 to 1.5.3 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#958 <https://github.com/ansys/actions/pull/958>`_

        * - Bump pypa/cibuildwheel from 3.0.1 to 3.1.4 in /build-ci-wheels in the build-related-actions group across 1 directory
          - `#966 <https://github.com/ansys/actions/pull/966>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update documentation for v10 release
          - `#828 <https://github.com/ansys/actions/pull/828>`_

        * - Add sbom files in github release note
          - `#912 <https://github.com/ansys/actions/pull/912>`_

        * - Use single quotes for literal in github action expression
          - `#918 <https://github.com/ansys/actions/pull/918>`_

        * - Update ``contributors.md`` with the latest contributors
          - `#923 <https://github.com/ansys/actions/pull/923>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - environment variable is missing after ``zizmor`` refactor
          - `#796 <https://github.com/ansys/actions/pull/796>`_

        * - ci_cd_release action
          - `#800 <https://github.com/ansys/actions/pull/800>`_

        * - install from poetry.lock if present
          - `#805 <https://github.com/ansys/actions/pull/805>`_

        * - remove marshmallow dependency limit
          - `#806 <https://github.com/ansys/actions/pull/806>`_

        * - allow to specify working directory
          - `#807 <https://github.com/ansys/actions/pull/807>`_

        * - avoid using pip cache with uv
          - `#811 <https://github.com/ansys/actions/pull/811>`_

        * - properly use poetry wheelhouse
          - `#817 <https://github.com/ansys/actions/pull/817>`_

        * - remove JSON builds
          - `#818 <https://github.com/ansys/actions/pull/818>`_

        * - build wheelhouse with poetry
          - `#826 <https://github.com/ansys/actions/pull/826>`_

        * - documentation
          - `#827 <https://github.com/ansys/actions/pull/827>`_

        * - input parameter generate-release-notes in release-github
          - `#832 <https://github.com/ansys/actions/pull/832>`_

        * - update to latest version
          - `#839 <https://github.com/ansys/actions/pull/839>`_

        * - discovery of artifacts in release-github
          - `#840 <https://github.com/ansys/actions/pull/840>`_

        * - default value for prune-uv-cache
          - `#850 <https://github.com/ansys/actions/pull/850>`_

        * - Housekeeping package clean actions
          - `#855 <https://github.com/ansys/actions/pull/855>`_

        * - Release-github python setup and sbom pattern
          - `#871 <https://github.com/ansys/actions/pull/871>`_

        * - Create a virtual environment in the changelog deployment action
          - `#872 <https://github.com/ansys/actions/pull/872>`_

        * - Install packages at system level
          - `#873 <https://github.com/ansys/actions/pull/873>`_

        * - Remove the usage of uv for doc-deploy-changelog
          - `#874 <https://github.com/ansys/actions/pull/874>`_

        * - Smoke test for poetry projects in editable mode
          - `#875 <https://github.com/ansys/actions/pull/875>`_

        * - Remove depreciated `pymeilisearch` options
          - `#913 <https://github.com/ansys/actions/pull/913>`_

        * - Correct deleted branch references
          - `#943 <https://github.com/ansys/actions/pull/943>`_

        * - Remove unnecessary tag and date from release notes
          - `#948 <https://github.com/ansys/actions/pull/948>`_

        * - Dependabot security alert
          - `#951 <https://github.com/ansys/actions/pull/951>`_

        * - ``check_vulnerabilities`` script for private repositories
          - `#955 <https://github.com/ansys/actions/pull/955>`_

        * - Correct spelling and improve description for changelog category determination
          - `#961 <https://github.com/ansys/actions/pull/961>`_

        * - Correct ci_cd_pr.yml configuration
          - `#969 <https://github.com/ansys/actions/pull/969>`_

        * - Issues causing release failure
          - `#977 <https://github.com/ansys/actions/pull/977>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - update CHANGELOG for v9.0.0
          - `#768 <https://github.com/ansys/actions/pull/768>`_

        * - update CHANGELOG for v9.0.1
          - `#772 <https://github.com/ansys/actions/pull/772>`_

        * - rewrite dependabot checks
          - `#774 <https://github.com/ansys/actions/pull/774>`_

        * - update CHANGELOG for v9.0.2
          - `#775 <https://github.com/ansys/actions/pull/775>`_

        * - update CHANGELOG for v9.0.3
          - `#781 <https://github.com/ansys/actions/pull/781>`_

        * - update CHANGELOG for v9.0.6
          - `#785 <https://github.com/ansys/actions/pull/785>`_

        * - update CHANGELOG for v9.0.7
          - `#792 <https://github.com/ansys/actions/pull/792>`_

        * - update CHANGELOG for v9.0.8
          - `#801 <https://github.com/ansys/actions/pull/801>`_

        * - use ansys/actions/doc-deploy-pr
          - `#802 <https://github.com/ansys/actions/pull/802>`_

        * - update uv settings
          - `#825 <https://github.com/ansys/actions/pull/825>`_

        * - remove deprecated line
          - `#830 <https://github.com/ansys/actions/pull/830>`_

        * - update dependabot inputs to match groups
          - `#841 <https://github.com/ansys/actions/pull/841>`_

        * - Update changelog for v9.0.12
          - `#854 <https://github.com/ansys/actions/pull/854>`_

        * - Improve smoke tests handling
          - `#861 <https://github.com/ansys/actions/pull/861>`_

        * - Add sbom artifacts to github release
          - `#862 <https://github.com/ansys/actions/pull/862>`_

        * - Update changelog for v9.0.13
          - `#869 <https://github.com/ansys/actions/pull/869>`_

        * - Update changelog for v10.0.4
          - `#877 <https://github.com/ansys/actions/pull/877>`_

        * - Update changelog for v10.0.5
          - `#881 <https://github.com/ansys/actions/pull/881>`_

        * - Update changelog for v10.0.6
          - `#885 <https://github.com/ansys/actions/pull/885>`_

        * - Update changelog for v10.0.7
          - `#889 <https://github.com/ansys/actions/pull/889>`_

        * - Update changelog for v10.0.8
          - `#891 <https://github.com/ansys/actions/pull/891>`_

        * - Update changelog for v10.0.9
          - `#899 <https://github.com/ansys/actions/pull/899>`_

        * - Update changelog for v10.0.10
          - `#904 <https://github.com/ansys/actions/pull/904>`_

        * - Update changelog for v10.0.11
          - `#909 <https://github.com/ansys/actions/pull/909>`_

        * - Use dependabot cooldown for pip and github actions
          - `#915 <https://github.com/ansys/actions/pull/915>`_

        * - Update changelog for v10.0.12
          - `#917 <https://github.com/ansys/actions/pull/917>`_

        * - Update CHANGELOG for v10.0.13
          - `#936 <https://github.com/ansys/actions/pull/936>`_

        * - Update ci_cd_night workflow
          - `#947 <https://github.com/ansys/actions/pull/947>`_

        * - Update CHANGELOG for v10.0.14
          - `#950 <https://github.com/ansys/actions/pull/950>`_

        * - Ensure manual approval on pr workflows
          - `#960 <https://github.com/ansys/actions/pull/960>`_

        * - Bump zizmor version
          - `#967 <https://github.com/ansys/actions/pull/967>`_

        * - Update CHANGELOG for v10.0.15
          - `#973 <https://github.com/ansys/actions/pull/973>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow to mix dependency groups and optional targets
          - `#836 <https://github.com/ansys/actions/pull/836>`_

        * - Remove unnecessary echo
          - `#905 <https://github.com/ansys/actions/pull/905>`_

        * - Update rolling release
          - `#974 <https://github.com/ansys/actions/pull/974>`_


`10.0.15 <https://github.com/ansys/actions/releases/tag/v10.0.15>`_ - September 01, 2025
========================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Temporary pin `typer` dependency (transitive)
          - `#971 <https://github.com/ansys/actions/pull/971>`_


`10.0.14 <https://github.com/ansys/actions/releases/tag/v10.0.14>`_ - August 06, 2025
=====================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Run safety on exported dependencies
          - `#920 <https://github.com/ansys/actions/pull/920>`_

        * - Add end of file newline to changelog fragment file on generation
          - `#931 <https://github.com/ansys/actions/pull/931>`_

        * - Keep running when advisories are not reachable
          - `#932 <https://github.com/ansys/actions/pull/932>`_

        * - ``check-vulnerabilities`` action on Windows and projects using ``poetry``
          - `#945 <https://github.com/ansys/actions/pull/945>`_


`10.0.13 <https://github.com/ansys/actions/releases/tag/v10.0.13>`_ - July 25, 2025
===================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Replace broken links with correct ones
          - `#930 <https://github.com/ansys/actions/pull/930>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Capitalization of changelog fragments
          - `#934 <https://github.com/ansys/actions/pull/934>`_


`10.0.12 <https://github.com/ansys/actions/releases/tag/v10.0.12>`_ - June 26, 2025
===================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Adding mention of pyansys dev guide for vulnerabilities
          - `#916 <https://github.com/ansys/actions/pull/916>`_


`10.0.11 <https://github.com/ansys/actions/releases/tag/v10.0.11>`_ - June 12, 2025
===================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Improving error message for smoke tests
          - `#908 <https://github.com/ansys/actions/pull/908>`_


`10.0.10 <https://github.com/ansys/actions/releases/tag/v10.0.10>`_ - June 11, 2025
===================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump softprops/action-gh-release from 2.2.2 to 2.3.2 in /release-github in the release-related-actions group across 1 directory
          - `#903 <https://github.com/ansys/actions/pull/903>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Wrong variable name for sphinx options
          - `#900 <https://github.com/ansys/actions/pull/900>`_

        * - Variable resolution
          - `#901 <https://github.com/ansys/actions/pull/901>`_


`10.0.9 <https://github.com/ansys/actions/releases/tag/v10.0.9>`_ - June 10, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update the description of the option named package-org.
          - `#893 <https://github.com/ansys/actions/pull/893>`_

        * - Document installation by uv
          - `#896 <https://github.com/ansys/actions/pull/896>`_


`10.0.8 <https://github.com/ansys/actions/releases/tag/v10.0.8>`_ - June 06, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Release-github artifacts attestation
          - `#890 <https://github.com/ansys/actions/pull/890>`_


`10.0.7 <https://github.com/ansys/actions/releases/tag/v10.0.7>`_ - June 06, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Doc build on windows input issues
          - `#888 <https://github.com/ansys/actions/pull/888>`_


`10.0.6 <https://github.com/ansys/actions/releases/tag/v10.0.6>`_ - June 05, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Use bash shell for windows
          - `#879 <https://github.com/ansys/actions/pull/879>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Raise warning if not using trusted publishers
          - `#883 <https://github.com/ansys/actions/pull/883>`_

        * - Missing skip-existing command handling
          - `#884 <https://github.com/ansys/actions/pull/884>`_


`10.0.5 <https://github.com/ansys/actions/releases/tag/v10.0.5>`_ - June 05, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Missing environment variable on pypi releasing
          - `#880 <https://github.com/ansys/actions/pull/880>`_


`10.0.4 <https://github.com/ansys/actions/releases/tag/v10.0.4>`_ - June 04, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Doc-deploy-changelog
          - `#876 <https://github.com/ansys/actions/pull/876>`_


`10.0.3 <https://github.com/ansys/actions/releases/tag/v10.0.3>`_ - June 03, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Smoke test for poetry projects in editable mode
          - `#875 <https://github.com/ansys/actions/pull/875>`_


`10.0.2 <https://github.com/ansys/actions/releases/tag/v10.0.2>`_ - June 03, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Remove the usage of uv for doc-deploy-changelog
          - `#874 <https://github.com/ansys/actions/pull/874>`_


`10.0.1 <https://github.com/ansys/actions/releases/tag/v10.0.1>`_ - June 03, 2025
=================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - check actions security action
          - `#725 <https://github.com/ansys/actions/pull/725>`_

        * - uv as default package manager
          - `#754 <https://github.com/ansys/actions/pull/754>`_

        * - check environment approval
          - `#776 <https://github.com/ansys/actions/pull/776>`_

        * - add compatibility with dependency groups
          - `#794 <https://github.com/ansys/actions/pull/794>`_

        * - pr documentation deployment and cleanup
          - `#799 <https://github.com/ansys/actions/pull/799>`_

        * - allow to specify working-directory
          - `#820 <https://github.com/ansys/actions/pull/820>`_

        * - option for maximum number of pr doc deployment
          - `#823 <https://github.com/ansys/actions/pull/823>`_

        * - ensure matching and metadata version
          - `#833 <https://github.com/ansys/actions/pull/833>`_

        * - add SBOM to wheelhouse action
          - `#834 <https://github.com/ansys/actions/pull/834>`_

        * - change branch naming in changelog action
          - `#837 <https://github.com/ansys/actions/pull/837>`_

        * - Support specification of ``bandit`` configuration file in check-vulnerabilities action
          - `#838 <https://github.com/ansys/actions/pull/838>`_

        * - capitalize fragments
          - `#852 <https://github.com/ansys/actions/pull/852>`_

        * - Prepend link to migration guide in github release notes
          - `#860 <https://github.com/ansys/actions/pull/860>`_

        * - Implementing basic smoke test for import
          - `#866 <https://github.com/ansys/actions/pull/866>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - bump actions/download-artifact from 4.1.9 to 4.2.1 in the github-actions group
          - `#770 <https://github.com/ansys/actions/pull/770>`_

        * - update action-gh-release
          - `#777 <https://github.com/ansys/actions/pull/777>`_

        * - bump softprops/action-gh-release from 2.2.1 to 2.2.2 in the release-related-actions group
          - `#786 <https://github.com/ansys/actions/pull/786>`_

        * - bump actions/download-artifact from 4.2.1 to 4.3.0 in the github-actions group
          - `#795 <https://github.com/ansys/actions/pull/795>`_

        * - update pygithub requirement from <2,>=1.59 to >=1.59,<3 in /check-vulnerabilities
          - `#842 <https://github.com/ansys/actions/pull/842>`_

        * - bump awalsh128/cache-apt-pkgs-action from 1.4.3 to 1.5.0 in /_doc-build-linux in the doc-related-actions group across 1 directory
          - `#845 <https://github.com/ansys/actions/pull/845>`_

        * - Bump the build-related-actions group across 1 directory with 2 updates
          - `#846 <https://github.com/ansys/actions/pull/846>`_

        * - bump softprops/action-gh-release from 2.2.1 to 2.2.2 in /release-github in the release-related-actions group across 1 directory
          - `#847 <https://github.com/ansys/actions/pull/847>`_

        * - bump dependabot/fetch-metadata from 2.3.0 to 2.4.0 in /hk-automerge-prs in the must-be-assigned-actions group across 1 directory
          - `#848 <https://github.com/ansys/actions/pull/848>`_

        * - bump the github-actions group across 11 directories with 4 updates
          - `#849 <https://github.com/ansys/actions/pull/849>`_

        * - Downgrade awalsh128/cache-apt-pkgs-action due to errors
          - `#856 <https://github.com/ansys/actions/pull/856>`_

        * - Bump the github-actions group across 1 directory with 2 updates
          - `#863 <https://github.com/ansys/actions/pull/863>`_

        * - Bump the build-related-actions group across 2 directories with 1 update
          - `#865 <https://github.com/ansys/actions/pull/865>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Update documentation for v10 release
          - `#828 <https://github.com/ansys/actions/pull/828>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - environment variable is missing after ``zizmor`` refactor
          - `#796 <https://github.com/ansys/actions/pull/796>`_

        * - ci_cd_release action
          - `#800 <https://github.com/ansys/actions/pull/800>`_

        * - install from poetry.lock if present
          - `#805 <https://github.com/ansys/actions/pull/805>`_

        * - remove marshmallow dependency limit
          - `#806 <https://github.com/ansys/actions/pull/806>`_

        * - allow to specify working directory
          - `#807 <https://github.com/ansys/actions/pull/807>`_

        * - avoid using pip cache with uv
          - `#811 <https://github.com/ansys/actions/pull/811>`_

        * - properly use poetry wheelhouse
          - `#817 <https://github.com/ansys/actions/pull/817>`_

        * - remove JSON builds
          - `#818 <https://github.com/ansys/actions/pull/818>`_

        * - build wheelhouse with poetry
          - `#826 <https://github.com/ansys/actions/pull/826>`_

        * - documentation
          - `#827 <https://github.com/ansys/actions/pull/827>`_

        * - input parameter generate-release-notes in release-github
          - `#832 <https://github.com/ansys/actions/pull/832>`_

        * - update to latest version
          - `#839 <https://github.com/ansys/actions/pull/839>`_

        * - discovery of artifacts in release-github
          - `#840 <https://github.com/ansys/actions/pull/840>`_

        * - default value for prune-uv-cache
          - `#850 <https://github.com/ansys/actions/pull/850>`_

        * - Housekeeping package clean actions
          - `#855 <https://github.com/ansys/actions/pull/855>`_

        * - Release-github python setup and sbom pattern
          - `#871 <https://github.com/ansys/actions/pull/871>`_

        * - Create a virtual environment in the changelog deployment action
          - `#872 <https://github.com/ansys/actions/pull/872>`_

        * - Install packages at system level
          - `#873 <https://github.com/ansys/actions/pull/873>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - update CHANGELOG for v9.0.0
          - `#768 <https://github.com/ansys/actions/pull/768>`_

        * - update CHANGELOG for v9.0.1
          - `#772 <https://github.com/ansys/actions/pull/772>`_

        * - rewrite dependabot checks
          - `#774 <https://github.com/ansys/actions/pull/774>`_

        * - update CHANGELOG for v9.0.2
          - `#775 <https://github.com/ansys/actions/pull/775>`_

        * - update CHANGELOG for v9.0.3
          - `#781 <https://github.com/ansys/actions/pull/781>`_

        * - update CHANGELOG for v9.0.6
          - `#785 <https://github.com/ansys/actions/pull/785>`_

        * - update CHANGELOG for v9.0.7
          - `#792 <https://github.com/ansys/actions/pull/792>`_

        * - update CHANGELOG for v9.0.8
          - `#801 <https://github.com/ansys/actions/pull/801>`_

        * - use ansys/actions/doc-deploy-pr
          - `#802 <https://github.com/ansys/actions/pull/802>`_

        * - update uv settings
          - `#825 <https://github.com/ansys/actions/pull/825>`_

        * - remove deprecated line
          - `#830 <https://github.com/ansys/actions/pull/830>`_

        * - update dependabot inputs to match groups
          - `#841 <https://github.com/ansys/actions/pull/841>`_

        * - Update changelog for v9.0.12
          - `#854 <https://github.com/ansys/actions/pull/854>`_

        * - Improve smoke tests handling
          - `#861 <https://github.com/ansys/actions/pull/861>`_

        * - Add sbom artifacts to github release
          - `#862 <https://github.com/ansys/actions/pull/862>`_

        * - Update changelog for v9.0.13
          - `#869 <https://github.com/ansys/actions/pull/869>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Allow to mix dependency groups and optional targets
          - `#836 <https://github.com/ansys/actions/pull/836>`_


`9.0.13 <https://github.com/ansys/actions/releases/tag/v9.0.13>`_ - May 30, 2025
================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Advanced search path
          - `#868 <https://github.com/ansys/actions/pull/868>`_


`9.0.12 <https://github.com/ansys/actions/releases/tag/v9.0.12>`_ - May 26, 2025
================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Check licenses logic alignment
          - `#853 <https://github.com/ansys/actions/pull/853>`_


`9.0.8 <https://github.com/ansys/actions/releases/tag/v9.0.8>`_ - May 06, 2025
==============================================================================

.. tab-set::


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - remove deprecations and v8 refs
          - `#798 <https://github.com/ansys/actions/pull/798>`_


`9.0.7 <https://github.com/ansys/actions/releases/tag/v9.0.7>`_ - April 29, 2025
================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - pin quarto version
          - `#791 <https://github.com/ansys/actions/pull/791>`_


`9.0.6 <https://github.com/ansys/actions/releases/tag/v9.0.6>`_ - April 21, 2025
================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - skip installation on doc-deploy-changelog
          - `#782 <https://github.com/ansys/actions/pull/782>`_

        * - add package key in towncrier.toml
          - `#783 <https://github.com/ansys/actions/pull/783>`_

        * - Add newline between environment variables in Python
          - `#784 <https://github.com/ansys/actions/pull/784>`_


`9.0.3 <https://github.com/ansys/actions/releases/tag/v9.0.3>`_ - April 18, 2025
================================================================================

.. tab-set::


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - add upper bound on marshmallow
          - `#780 <https://github.com/ansys/actions/pull/780>`_


`9.0.2 <https://github.com/ansys/actions/releases/tag/v9.0.2>`_ - April 09, 2025
================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - build-wheelhouse: remove new lines inside run block
          - `#761 <https://github.com/ansys/actions/pull/761>`_


`9.0.1 <https://github.com/ansys/actions/releases/tag/v9.0.1>`_ - April 09, 2025
================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - fix link
          - `#769 <https://github.com/ansys/actions/pull/769>`_


`9.0.0 <https://github.com/ansys/actions/releases/tag/v9.0.0>`_ - April 08, 2025
================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - bump sphinx from 8.2.1 to 8.2.3 in /requirements
          - `#710 <https://github.com/ansys/actions/pull/710>`_

        * - bump ansys-sphinx-theme from 1.3.2 to 1.3.3 in /requirements
          - `#729 <https://github.com/ansys/actions/pull/729>`_

        * - bump the github-actions group with 2 updates
          - `#746 <https://github.com/ansys/actions/pull/746>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - setup changelog
          - `#699 <https://github.com/ansys/actions/pull/699>`_

        * - add SECURITY.md
          - `#709 <https://github.com/ansys/actions/pull/709>`_

        * - add CONTRIBUTING.md
          - `#712 <https://github.com/ansys/actions/pull/712>`_

        * - change migration guide version to v8.2
          - `#713 <https://github.com/ansys/actions/pull/713>`_

        * - extend v8.2 new features notes
          - `#718 <https://github.com/ansys/actions/pull/718>`_

        * - log deprecation only for trusted publishers
          - `#719 <https://github.com/ansys/actions/pull/719>`_

        * - fix vale warning
          - `#737 <https://github.com/ansys/actions/pull/737>`_

        * - do not check link on www.x.org/*
          - `#755 <https://github.com/ansys/actions/pull/755>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - use ansys/pip-licenses to handle PEP 639
          - `#698 <https://github.com/ansys/actions/pull/698>`_

        * - syntax
          - `#714 <https://github.com/ansys/actions/pull/714>`_

        * - avoids installing project and provides support for non-python projects
          - `#715 <https://github.com/ansys/actions/pull/715>`_

        * - rolling release job
          - `#716 <https://github.com/ansys/actions/pull/716>`_

        * - major variable
          - `#717 <https://github.com/ansys/actions/pull/717>`_

        * - default should be false for "generate release notes" entry
          - `#745 <https://github.com/ansys/actions/pull/745>`_

        * - drop build and wheel packages
          - `#756 <https://github.com/ansys/actions/pull/756>`_

        * - optional build and wheel installation
          - `#762 <https://github.com/ansys/actions/pull/762>`_

        * - use trusted publishers from PyPA action
          - `#763 <https://github.com/ansys/actions/pull/763>`_

        * - github-ref
          - `#764 <https://github.com/ansys/actions/pull/764>`_

        * - tag check
          - `#766 <https://github.com/ansys/actions/pull/766>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - nightly deployment does not have the CNAME
          - `#711 <https://github.com/ansys/actions/pull/711>`_

        * - update CHANGELOG for v8.2.11
          - `#721 <https://github.com/ansys/actions/pull/721>`_

        * - update CHANGELOG for v8.2.13
          - `#724 <https://github.com/ansys/actions/pull/724>`_

        * - update CHANGELOG for v8.2.16
          - `#728 <https://github.com/ansys/actions/pull/728>`_

        * - update CHANGELOG for v8.2.26
          - `#733 <https://github.com/ansys/actions/pull/733>`_

        * - update CHANGELOG for v8.2.27
          - `#741 <https://github.com/ansys/actions/pull/741>`_

        * - update CHANGELOG for v8.2.28
          - `#743 <https://github.com/ansys/actions/pull/743>`_

        * - update CHANGELOG for v8.2.30
          - `#749 <https://github.com/ansys/actions/pull/749>`_

        * - changelog action should depend on rolling release
          - `#750 <https://github.com/ansys/actions/pull/750>`_

        * - refactor logic for PRs opened by dependabot
          - `#751 <https://github.com/ansys/actions/pull/751>`_

        * - add dependabot cooldown for pip
          - `#752 <https://github.com/ansys/actions/pull/752>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - warn about release pypi deprecation and encourage to use trusted publisher
          - `#707 <https://github.com/ansys/actions/pull/707>`_

        * - use SHA version for pypa/gh-action-pypi-publish
          - `#734 <https://github.com/ansys/actions/pull/734>`_

        * - use full length commit SHA instead of tags for external github actions
          - `#739 <https://github.com/ansys/actions/pull/739>`_

        * - remove trusted publisher
          - `#758 <https://github.com/ansys/actions/pull/758>`_


`8.2.30 <https://github.com/ansys/actions/releases/tag/v8.2.30>`_ - March 25, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - clarify comment statement on release-github action
          - `#748 <https://github.com/ansys/actions/pull/748>`_


`8.2.28 <https://github.com/ansys/actions/releases/tag/v8.2.28>`_ - March 21, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - sanity check on inputs for release-github action
          - `#742 <https://github.com/ansys/actions/pull/742>`_


`8.2.27 <https://github.com/ansys/actions/releases/tag/v8.2.27>`_ - March 20, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - add documentation on automerge action
          - `#740 <https://github.com/ansys/actions/pull/740>`_


`8.2.26 <https://github.com/ansys/actions/releases/tag/v8.2.26>`_ - March 14, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - release-github body
          - `#732 <https://github.com/ansys/actions/pull/732>`_


`8.2.16 <https://github.com/ansys/actions/releases/tag/v8.2.16>`_ - March 11, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - fix github variable
          - `#727 <https://github.com/ansys/actions/pull/727>`_


`8.2.13 <https://github.com/ansys/actions/releases/tag/v8.2.13>`_ - March 06, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - install for Python libraries
          - `#723 <https://github.com/ansys/actions/pull/723>`_


`8.2.11 <https://github.com/ansys/actions/releases/tag/v8.2.11>`_ - March 05, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - tags
          - `#720 <https://github.com/ansys/actions/pull/720>`_


`8.2.10 <https://github.com/ansys/actions/releases/tag/v8.2.10>`_ - March 05, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - extend v8.2 new features notes
          - `#718 <https://github.com/ansys/actions/pull/718>`_

        * - log deprecation only for trusted publishers
          - `#719 <https://github.com/ansys/actions/pull/719>`_


`8.2.5 <https://github.com/ansys/actions/releases/tag/v8.2.5>`_ - March 04, 2025
================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - bump sphinx from 8.2.1 to 8.2.3 in /requirements
          - `#710 <https://github.com/ansys/actions/pull/710>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - setup changelog
          - `#699 <https://github.com/ansys/actions/pull/699>`_

        * - add SECURITY.md
          - `#709 <https://github.com/ansys/actions/pull/709>`_

        * - add CONTRIBUTING.md
          - `#712 <https://github.com/ansys/actions/pull/712>`_

        * - change migration guide version to v8.2
          - `#713 <https://github.com/ansys/actions/pull/713>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - syntax
          - `#714 <https://github.com/ansys/actions/pull/714>`_

        * - avoids installing project and provides support for non-python projects
          - `#715 <https://github.com/ansys/actions/pull/715>`_

        * - rolling release job
          - `#716 <https://github.com/ansys/actions/pull/716>`_

        * - major variable
          - `#717 <https://github.com/ansys/actions/pull/717>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - nightly deployment does not have the CNAME
          - `#711 <https://github.com/ansys/actions/pull/711>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - warn about release pypi deprecation and encourage to use trusted publisher
          - `#707 <https://github.com/ansys/actions/pull/707>`_
