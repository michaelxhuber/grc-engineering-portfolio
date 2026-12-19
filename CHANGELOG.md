# Changelog

All notable changes to this portfolio are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [1.2.0] - 2026-12-19

### Added
- [Mechanical traceability](traceability.json) connects ISMS artefacts, implementations, tests and evidence IDs. CI keeps `site/` and `isms-templates/` at the `e72855e` baseline ([#4](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/4)).
- The MCP Rego policy checks registered humans, intersects human and agent scopes, filters tool discovery and rejects self-approval ([#5](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/5)).
- The Python stdio proxy checks single-use signed approvals and records decisions before dispatch. OPA and audit failures block calls ([#6](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/6)).
- The [local MCP demo](engineering/mcp-policy-gate/README.md) compares audit and mock dispatch logs and emits OSCAL 1.2.2 Assessment Results. CI validates the output against the pinned NIST schema. The [case study](engineering/mcp-policy-gate/CASE-STUDY.md) explains partial coverage of ART-AF60662E ([#7](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/7)).

### Fixed
- Corrected the A.8.29 secure development and testing mapping and the workflow identity used to verify signed evidence. Conftest now rejects empty plans across all three historical AWS policy namespaces ([#4](https://github.com/michaelxhuber/grc-engineering-portfolio/pull/4)).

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
