---
name: adapt-isms-template
description: Adapt one or more of this repository's ISO/IEC 27001:2022 ISMS templates (isms-templates/*.md) to a real organization, by matching its roles, governance, size, country, scope and existing documents, then check the result. Use this whenever someone wants to use, tailor, customise, localise or "make this policy ours" for a template from this repo, asks which templates they need for ISO 27001, NIS2 or a SOC 2 start, or wants an adapted policy, procedure, control or record reviewed against the original. This applies even when they only name a topic ("I need an access control policy for our 40-person SaaS company").
---

# Adapt an ISMS template

The templates in `isms-templates/` describe one fictional organization in full. It is a German GmbH with fewer than 500 employees, a CEO and a CFO as Geschäftsführung, a CISO, an ISMS Manager and about 30 canonical roles. All the templates link to each other.

The aim is a document the user's organization could adopt. It should use their roles and their governance, and keep every requirement that still applies. Every change should be one the user can see and defend in an audit.

## 1. Learn the organization first

Ask for anything you can't read from the conversation or from files the user gave you. Ask in one message, not one question at a time:

- **Organization:** legal form, country, and headcount. The templates assume a GmbH with fewer than 500 employees.
- **Governance:** who forms top management, whether there is a board or supervisory body, and who owns information security. In small companies, one person often holds several roles.
- **ISMS scope:** sites, products, cloud or on-premises, and suppliers that matter.
- **Frameworks in scope:** for example ISO 27001 only, or also NIS2, SOC 2, PCI DSS or GDPR.
- **Existing documents:** documents the adapted one must agree with, or replace.
- **Output language and spelling.** The templates are in British English.
- **Which templates.** If the user only names a topic, find candidates in `portfolio/library.md` (titles, types and frameworks) and `portfolio/soa.md` (Annex A controls). Propose a short list.

If the user wants a quick draft, make sensible assumptions instead of asking, and list them at the top of the change log.

## 2. Map the roles

Read `isms-templates/roles-and-responsibilities.md`. Build a role map from each canonical role to the user's title, or to "merged into X" or "not used". Show the map to the user before you rewrite anything, because every template depends on it.

When you merge roles, keep the separations the templates rely on. Flag a conflict instead of silently merging these:
- No one approves their own access, change or exception.
- The Internal ISMS Auditor does not audit their own work (ISO/IEC 27001 9.2.2).
- Whoever runs a process does not verify their own corrective action.
- Risk acceptance stays with the authority set for the risk level.

For a very small team, propose an external auditor or a peer review instead.

## 3. Adapt each template

Write the adapted files to a new folder that the user chooses, for example `adapted/<org-slug>/` (`adapted/` is gitignored). **Don't edit `isms-templates/`.** Keep it untouched as the upstream reference copy so you can pull updates and compare your adapted files against the original.

For each template:

1. **Keep the structure.** Keep the title, the metadata list, the Framework mapping and the section headings. Keep the Artefact ID, so the user can trace the document back to this source, unless the user has their own numbering.
2. **Roles.** Replace every canonical role with the user's title from the role map. Rewrite the Roles & Responsibilities table to match.
3. **Governance and law.** Replace the German specifics with the user's equivalents, or remove them when they have none:
   - GmbH, Geschäftsführung, Gesellschafterversammlung, Aufsichtsrat and Beirat;
   - HinSchG, interne Meldestelle and Vertrauensanwalt;
   - German statutory retention and cookie references (such as § 257 HGB, § 147 AO and § 25 TDDDG).

   Never invent a law or a clause. Where you aren't sure of the local equivalent, put `{Confirm: ...}` in the text and list it as an open question.
4. **Requirements.** Keep every "shall". If a requirement doesn't fit the organization:
   - Don't delete it quietly.
   - Either scale it, and say how, for example "quarterly" becomes "semi-annually, because of the team size".
   - Or remove it and record why.

   Both kinds of change go in the change log. Auditors look for them.
5. **Scope.** Make the Scope section match the user's ISMS scope.
6. **Links.** Templates link to other templates, for example a link to `risk-acceptance-criteria.md`. For each link, do one of these:
   - keep it, if that template is also being adapted;
   - point it at the user's existing document;
   - list it as a document they still need.
7. **Framework mapping.** Keep only the frameworks in scope. Use clause IDs only, in the formats that `tools/validate_templates.py` accepts. Never copy normative text from ISO, CIS, PCI DSS or other standards.
8. **Placeholders and example markers.** Fill `{Name}`, `{Date}`, `{Email}`, `[contact removed]` and the other `{…}` fields when the user gave the value, and replace or remove `[EXAMPLE]` rows. Otherwise leave `{…}` placeholders in place for the user to fill.
9. **Licence.** The templates are CC BY 4.0. Keep the footer line, or replace it with an attribution such as "Adapted from Michael Huber's ISMS templates (CC BY 4.0)". The licence requires credit.

## 4. Check the result

Run the checker on the output folder:

```bash
python3 .agents/skills/adapt-isms-template/scripts/check_adapted.py adapted/<org-slug> --roles role-map.json
```

`role-map.json` maps each canonical role to the user's title, or to `null` when the role isn't used. If you put a change log or notes file inside the same folder, pass `--exclude change-log.md` (repeatable) or save it outside the checked folder so the checker doesn't flag the documented old roles and German terms. The checker reports:
- `{…}` placeholders, `[contact removed]` and `[EXAMPLE]` markers that are still open;
- links to templates that aren't in the folder;
- canonical role titles (singular or plural) or German governance and statutory terms that are still there;
- framework IDs that `tools/validate_templates.py` would reject;
- a missing licence attribution.

Fix what is a real problem. Then report the rest as open items.

## 5. Hand over

Give the user:
- the adapted files;
- the role map;
- a change log for each document: roles replaced, requirements scaled or removed and why, and governance and legal changes;
- the open questions;
- the documents they still need.

Remind them that the adapted documents are a starting point and not legal advice. The organization still has to approve, implement and evidence each one.
