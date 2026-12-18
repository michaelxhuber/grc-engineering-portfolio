# Changelog

All notable changes to this portfolio are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [1.1.0] - 2026-12-18

### Added
- `AGENTS.md` contributor and AI coding agent guide covering sync boundaries, verification commands, repository rules, and pull request conventions.
- `adapt-isms-template` agent skill (`.agents/skills/adapt-isms-template/`, symlinked from `.claude/skills/adapt-isms-template`) with the stdlib-only `check_adapted.py` verification script and unit tests.
- README: added an 80-second walkthrough video tracing ISO 27001 control A.8.24 from the SoA through Rego policy to auditor evidence.

## [1.0.1] - 2026-12-18

### Fixed
- Evidence collector: A.8.13 (Information backup) now fails closed when no backup evidence is configured. Before, an unconfigured run could pass by inspecting whatever git repository it ran from ([#2](https://github.com/michaelxhuber/grc-engineering-portfolio/issues/2)).

## [1.0.0] - 2026-12-18

First public release.
