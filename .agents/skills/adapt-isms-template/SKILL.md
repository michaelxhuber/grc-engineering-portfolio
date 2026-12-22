---
name: adapt-isms-template
description: Adapt one or more of this repository's ISO/IEC 27001:2022 ISMS templates (isms-templates/*.md) to a real organization (roles, governance, size, country, scope, frameworks and links) or review an already-adapted policy, procedure, control or record against its upstream template, then check the result with scripts/check_adapted.py. Use whenever someone wants to use, tailor, customise, localise or audit-review a template from this repo, or asks which templates they need for ISO 27001, NIS2, GDPR, PCI DSS, NIST CSF, ISO 22301 or a SOC 2 baseline (even if they only name a topic such as "an access control policy for our 40-person SaaS company").
---

# Adapt or review an ISMS template

The templates in `isms-templates/` describe one fictional organization in full: a German GmbH with fewer than 500 employees, a CEO and a CFO as Geschäftsführung, a CISO, an ISMS Manager and about 30 canonical roles. Nearly all templates link to each other.

Choose the mode that fits the request:
- **Adapt mode (Sections 1–5):** turn one or more upstream templates in `isms-templates/` into documents the user's organization can adopt and defend in an audit.
- **Review mode (Section 6):** compare an already-adapted document against its upstream template in `isms-templates/` and assess audit readiness.

**Workspace pre-flight check:** verify that `isms-templates/` and `portfolio/library.md` exist in the current workspace (or at a clone path the user provides). If this skill was installed standalone into another repository (for example via `npx skills add`), do **not** invent template contents or clauses: ask the user to clone `https://github.com/michaelxhuber/grc-engineering-portfolio` or provide the local path to their clone for Adapt mode and template-diff Review mode. Note that `scripts/check_adapted.py` still runs standalone outside the repository on any adapted folder or `.md` file to check placeholders, markers, roles, German terms, framework IDs and attribution.

---

## 1. Learn the organization first

Ask for anything you can't read from the conversation or from files the user gave you. Ask in one message, not one question at a time:

- **Organization:** legal name, legal form, country and headcount. The templates assume a German GmbH with fewer than 500 employees.
- **Governance:** who forms top management, whether there is a board or supervisory body, and who owns information security. In small teams, one person often holds several roles.
- **ISMS scope:** sites (or remote-only), products, cloud or on-premises environments, and key suppliers.
- **Frameworks in scope:** for example ISO 27001 only, or also NIS2, GDPR, PCI DSS, NIST CSF, ISO 22301, SOC 2, HIPAA or DORA.
- **Existing documents:** documents the adapted one must agree with or replace.
- **Output language and spelling:** the upstream templates mix British English (`authorises`, `minimised`, `programme`, `Licence`) with US `organization*`. Ask which variant (UK English, US English or another language) to normalize to.
- **Which templates:** if the user only names a topic or framework:
  - Read `portfolio/library.md` for **titles, types and descriptions** (it does not list framework mappings).
  - Read `portfolio/soa.md` for **ISO/IEC 27001:2022 Annex A controls**.
  - To filter by framework (such as NIS2, GDPR, PCI DSS, NIST CSF, CIS Controls v8 or ISO 22301), search the `## Framework mapping` blocks across `isms-templates/*.md`.
  - **SOC 2 note:** only one template (`isms-templates/ai-supply-chain-security-control.md`) carries a native `SOC 2` mapping line. For a SOC 2 baseline, select the matching ISO 27001/27002 governance, access, change, incident, risk, HR, supplier, logging and backup templates, state that SOC 2 criteria are not pre-mapped across the library, and list clean proposed Trust Services Criteria IDs in `## Framework mapping` while placing the `{Confirm: ...}` verification note outside `## Framework mapping` (for example in the introduction or `change-log.md`) so the checker does not reject it as a malformed mapping line.

**Quick-draft rule:** if the user asks for a quick draft, do not block on an intake questionnaire or role-map sign-off. Make sensible assumptions, put both the assumptions and the provisional role map (with flagged SoD conflicts) at the top of the separate `change-log.md` (not inside the adapted policy body, where old role names would trigger checker errors), and note that the role map must be confirmed before adapting further templates.

## 2. Map the roles

Read `isms-templates/roles-and-responsibilities.md`. Include both the role tables and the prose-only roles (`Internal ISMS Auditor`, `Line Manager` and the `ISMS Steering Committee`), and watch for table labels that combine acronym and title (`COO (Chief Operating Officer)`) as well as indirect references inside templates (for example `Control Owner of [Access and Identity Security Management]` refers to `IT Operations Manager` in that linked control).

Outside quick-draft mode, show the role map to the user before rewriting anything, because every template depends on it.

When you merge roles, preserve the separations the templates rely on and flag conflicts instead of silently collapsing them:
- No one approves their own access, change or exception.
- The `Internal ISMS Auditor` does not audit their own work (ISO/IEC 27001 9.2.2) — never merge it with `CISO`, `ISMS Manager`, `IT Operations Manager`, `Change Manager` or any process/control owner.
- Whoever runs a process does not verify their own corrective action.
- Document owner (`ISMS Manager`) and document approver (`CISO`) stay separate where team size allows.
- Risk acceptance stays with an authority proportionate to the risk level.

**Small-team fallbacks:**
- For internal audits, propose an external auditor or an independent peer reviewer outside the audited function.
- When the 4-tier GmbH risk-acceptance matrix or 3-member ISMS Steering Committee quorum cannot be staffed (for example a 2-executive startup), collapse to the organization's actual executive tiers while keeping dual sign-off or board/peer review for High and Critical risks, and record the collapsed matrix in the change log.

## 3. Adapt each template

Write adapted files to a folder outside `isms-templates/` that the user chooses, for example `adapted/<org-slug>/` (`adapted/` is gitignored). Save the machine-readable role map inside that same gitignored folder (`adapted/<org-slug>/role-map.json`), never in the repository root. **Never edit `isms-templates/`.**

For each template:

1. **Structure and document control.** Keep the title, `Artefact ID` (for upstream traceability unless the user has their own IDs), `## Framework mapping` and the substantive section headings. Replace repository scaffolding (`## Template`, `- Requirement:`, `- PDCA phase:`) with an ISO/IEC 27001 Clause 7.5.2 document-control header (Version, Status, Owner, Approver, Effective Date, Next Review Date, Classification) unless the user wants to keep the template header. When you remove `## Template`, promote the headings beneath it by one level (`###` -> `##`, `####` -> `###`) so substantive sections do not nest under `## Framework mapping`.
2. **Roles.** Replace every canonical role across all structures — not only `Roles & Responsibilities` tables (present in 48 templates), but also `Control Specification` (`Control owner` / `Operator` in controls), `Ownership and Responsibilities` (in records), body prose, spelled-out titles (`Chief Information Security Officer`, `Data Protection Officer`, `Chief Executive Officer`, `Chief Financial Officer`, `Chief Operating Officer`), lowercase/hyphenated forms (`Control owner`, `line-manager`), and compound phrases (`Process and System Owners`). Where a template mentions `"ISMS Roles and Terminology"` (27 templates), point it at the adapted Roles and Responsibilities record.
3. **Governance, law and spelling.** Normalize spelling consistently to the user's chosen English variant (or target language). Replace German specifics with local equivalents, or remove them if inapplicable:
   - GmbH, Geschäftsführung, Geschäftsführer, Gesellschafterversammlung, Aufsichtsrat and Beirat;
   - HinSchG, Hinweisgeberschutzgesetz, interne Meldestelle and Vertrauensanwalt;
   - German statutory and technical references (§ 257 HGB, § 147 AO, § 25 TDDDG, AGG / German General Equal Treatment Act, BSI TR-02102, IT-Grundschutz).

   Never invent a law or clause. Where a local equivalent is uncertain, insert `{Confirm: ...}` and list it as an open question. If the user's organization *is* subject to German law, keep the applicable German terms and pass `--keep-german` to the checker.
4. **Requirements ("shall" clauses).** Keep every `"shall"` unless it genuinely does not fit:
   - Never delete or weaken a requirement silently.
   - Do not replace periodic obligations with unauditable wording such as `"as needed"`.
   - When scaling a cadence or mechanism, state the new bound and rationale (for example "quarterly becomes semi-annually, with risk-based review after major changes").
   - When dropping a control (for example physical access for a remote-only company, or DLP not yet deployed), check the rest of the document for contradictions (such as MFA or DLP cited in multiple sections), note the required Statement of Applicability (SoA) or formal risk-acceptance update, and record every change in the change log.
5. **Scope.** Align the Scope section with the user's real locations, cloud/on-prem stack and suppliers.
6. **Links.** Templates cross-link heavily (most link to 7–26 sibling files). Distinguish **load-bearing dependencies** (such as a linked control's Monitoring Specification that defines the policy's Measure of Achievement, or `risk-acceptance-criteria.md` for exception signers) from optional cross-references. For each link:
   - keep the relative `.md` link if that template is being adapted in the same folder;
   - point it at the user's existing document (never leave a link escaping `adapted/<org-slug>/` back to `isms-templates/`);
   - or list it under documents still needed, and flag load-bearing dependencies that make the document incomplete until adopted or summarized inline.
7. **Framework mapping.** Keep only frameworks in scope, using clean `- Framework: ID, ID` bullets in the formats `tools/validate_templates.py` accepts — never copy normative text and never put prose or `{Confirm: ...}` notes inside `## Framework mapping` (place any verification note in the introduction or `change-log.md`).
   - **ISO 27001-only trap:** 147 of 205 templates map Annex A controls under `ISO 27002` (without `A.`) and have no `ISO 27001` line. Do **not** leave `## Framework mapping` empty: either retain `ISO 27002` or convert its Annex A numbers to `ISO 27001: A.x.y` (for example `ISO 27002: 5.15` -> `ISO 27001: A.5.15`).
   - For frameworks outside the 11 built-in patterns (such as HIPAA, DORA, UK GDPR or BSI C5), use clause IDs only and pass `--allow-framework <NAME>` to `check_adapted.py`.
8. **Organization name, placeholders and template markers.**
   - Replace generic `"the organization"` with the user's organization name and fix redaction grammar (for example `"no the organization information"` -> `"no Acme information"`).
   - Remove unfilled-template notices (`"This is an unfilled template..."`), `[EXAMPLE]` / `[EXAMPLE — …]` / `[EXAMPLE ROWS]` rows, `[TEMPLATE — complete before use]`, `[Fictional …]`, `[contact removed]`, `[website removed]` and `+XX XXX XXX XXXX`.
   - Fill `{…}` curly placeholders and `[…]` bracket placeholders (`[Legal Entity Name]`, `[Date]`, `[Name and title]`, `[products and services]`, etc.) when the user gave the value; otherwise leave them visible as open items for handover.
9. **Licence.** The templates are CC BY 4.0. Keep both the licence identifier (`CC BY 4.0` or `CC-BY-4.0`) **and** creator credit (`Michael Huber`), for example `"Adapted from Michael Huber's ISMS templates (CC BY 4.0)"`.

## 4. Check the result

Run `scripts/check_adapted.py` (located next to this `SKILL.md`; from the repository root, `.agents/skills/adapt-isms-template/scripts/check_adapted.py`) on the adapted folder or a single adapted `.md` file:

```bash
python3 .agents/skills/adapt-isms-template/scripts/check_adapted.py \
  adapted/<org-slug> \
  --roles adapted/<org-slug>/role-map.json \
  --exclude change-log.md
```

Useful flags:
- `--keep-german` — for organizations governed by German law that intentionally retain GmbH/HGB/AO/TDDDG/HinSchG/AGG terms.
- `--allow-framework NAME` (repeatable) — allow an extra framework name (such as `HIPAA` or `DORA`) while still rejecting normative prose.
- `--allow-open` — exit `0` when zero `[ERROR]` items remain even if intentional `[OPEN]` handover items (open placeholders or unadapted sibling links) are still listed.

`role-map.json` must map each canonical role directly to the final replacement title string or JSON `null` — never to `"merged into X"`, `"not used"`, empty strings or chained targets.

The checker separates findings into:
- **`[ERROR]` (must fix before handover):** leftover canonical roles (including spelled-out executive titles, lowercase/hyphen variants and unlabelled form blocks), Segregation of Duties collisions (`Internal ISMS Auditor` sharing a title with operational/security roles), German governance/statutory terms (unless `--keep-german`), template markers (`[EXAMPLE…]`, `[TEMPLATE…]`, `[Fictional…]`, `[contact/website removed]`, `+XX…`, unfilled-template notices), unclosed code fences, links escaping the adapted folder, invalid/unknown/empty framework mappings, and missing CC BY 4.0 or author attribution.
- **`[OPEN]` (review or hand over):** open `{…}` and `[…]` placeholders, links to sibling templates not yet adapted, and `ISMS Manager`/`CISO` merge review items.

Fix every `[ERROR]`, then report any remaining `[OPEN]` items in the handover.

## 5. Hand over

Give the user:
- the adapted files (and `adapted/<org-slug>/role-map.json`);
- the role map (including flagged SoD splits or compensating controls);
- a change log per document: assumptions (for quick drafts), roles replaced, requirements scaled or removed with rationale, and governance/legal/framework changes;
- the open questions (`{Confirm: ...}` and unfilled placeholders);
- the documents still needed, separating load-bearing dependencies from optional cross-references.

Remind the user that adapted documents are a starting point, not legal advice, and must be formally approved, implemented and evidenced by the organization.

---

## 6. Review an adapted document against the original

When the user asks to review an already-adapted policy, procedure, control or record against its upstream template:

1. **Locate and diff the source template.** Match by `Artefact ID`, title or filename in `isms-templates/`. If no match exists, tell the user and ask which template it came from. Run `diff -u isms-templates/<file>.md <adapted-file>` first so single dropped list items, cadence swaps and partial role replacements are immediately visible.
2. **Run `check_adapted.py`.** Pass the single adapted `.md` file (or folder). If the user did not supply `role-map.json`, infer a temporary one by comparing **both** the role table **and** body prose (`Monitoring and Review`, `Control Specification`, approval lines) against the upstream template — flagging any role mapped inconsistently across sections — and pass it via `--roles -` (stdin) or a temporary JSON file. Pass `--keep-german` if the user operates under German law.
3. **Diff substantive obligations.** Compare every `"shall"`, cadence, threshold and exception rule against the upstream template:
   - Flag silently removed requirements, unauditable weakenings (such as `"quarterly"` -> `"as needed"`), and dropped core controls (such as privileged MFA) lacking risk acceptance and SoA reconciliation.
   - Check internal consistency across sections of the adapted document (for example MFA dropped in Privileged Access while still mandated in Authentication or Monitoring).
4. **Audit governance and Segregation of Duties.** Flag ISO/IEC 27001 9.2.2 self-audit merges (`Internal ISMS Auditor` merged into `CISO`, `ISMS Manager` or an operational lead), self-approval of access/changes/policies, and collapsed oversight where an operational head also owns security assurance without a compensating control.
5. **Check dependencies, jurisdiction, Clause 7.5 and attribution.** Verify load-bearing linked documents exist or are replaced; confirm mandatory local statutory obligations (such as UK GDPR / DPA 2018 or US breach laws, which stay in scope under ISO/IEC 27001 Clause 4.2 and Annex A.5.31 even for an "ISO 27001 only" company) are addressed in prose, the Legal Requirements Register or mapped via `--allow-framework`; verify ISO 27001 Clause 7.5.2 document-control fields are present, `## Framework mapping` matches in-scope frameworks (including the `ISO 27002` -> `ISO 27001: A.*` check), and CC BY 4.0 + `Michael Huber` attribution is intact.
6. **Deliver an audit-readiness report:**
   - **Verdict:** Ready for approval / Gaps to close / Not audit-ready (state that document review alone does not prove operating evidence).
   - **Findings grouped by severity:**
     1. *Audit nonconformities & SoD failures* (blockers for certification/attestation);
     2. *Internal contradictions, missing load-bearing dependencies & jurisdiction/framework gaps*;
     3. *Template hygiene & licence attribution leftovers*.
   - **Concrete remediation actions** mapped to exact sections of the adapted document.
