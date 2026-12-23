# Framework mappings as data

Each of the 205 templates lists related requirements from up to 11 frameworks. [`framework-mappings.json`](framework-mappings.json) holds the same references for scripts and AI agents. It is generated from the templates, and CI fails if the two differ.

## Use it

```bash
# Which templates relate to this requirement?
python3 tools/framework_mappings.py --id "NIS2" "Article 21(2)(c)"

# What does one template map to?
python3 tools/framework_mappings.py --template backup-policy
```

Both commands print JSON and need only Python 3. Each matching template appears once, with its strongest match type and the IDs it cites:
- `exact`: the template cites this ID.
- `broader`: the template cites its parent, for example `16` when you ask for `16.1` or `Prepare` when you ask for `P-1`.
- `narrower`: the template cites a part of it, for example `Article 21(2)(c)` when you ask for `Article 21(2)`.

You can also read the file directly:

```bash
jq -r '.templates[] | select(.mappings["ISO 27002"] // [] | index("8.13")) | .path' portfolio/framework-mappings.json
```

The templates list Annex A controls under `ISO 27002`. A lookup for `ISO 27001` and `A.8.13` finds them too.

## What the checks prove

[`tools/validate_templates.py`](../tools/validate_templates.py) rejects an ID that doesn't exist in its framework. The ID lists come from these sources:

| Framework | Source of the ID list |
|---|---|
| NIST CSF 2.0, NIST SP 800-37 Rev. 2 | NIST publications |
| NIS2, GDPR | Official EU texts. GDPR IDs are checked to the article, and NIS2 IDs to the article or, for Articles 20, 21 and 23, to the paragraph. |
| PCI DSS v4.0.1 | PCI SSC standard |
| SOC 2 | AICPA TSP section 100 |
| ISO 22301:2019 | Published table of contents, to the third level. The 11 fourth-level references below 8.4.2, 8.4.3, 8.4.4 and 9.3.3 are not in it. |
| ISO/IEC 27001, 27002 and 42001 | Public control and clause lists from other publishers. The standards themselves are not free to read. |
| CIS Controls v8 | Public copy of the safeguard list, not the CIS download |

No tool can prove that a reference fits its template. The references were compared with the purpose and text of the templates, which is a judgement. An auditor may still see some of them differently. A reference means that the topics are related. It does not show that a requirement is met.

[CC BY 4.0](../LICENSE) · Code under [MIT](../LICENSE-CODE) · Michael Huber
