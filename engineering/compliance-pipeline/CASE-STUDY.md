# Michael Huber: A Historical AWS Compliance-as-Code Demonstration

A historical six-week AWS pipeline demonstration (resources destroyed the same day; signed evidence bundle retained as an external CI artifact, not committed to Git). A cloud change is implemented in Terraform, checked by fail-closed Rego policies, blocked when non-compliant or missing plan structure, signed with keyless Cosign, observed once in AWS, and described in OSCAL. Screenshots and a quarterly console review are not the proof.

## The system

1. Terraform implements SC-28, AC-3, CM-6, and AU-3 on one S3 pair.
2. Rego checks `SC-28`, `AC-3`, and `CM-6` on committed Terraform plan JSON and fails closed on missing/empty `{}` plan structure (9/9 `opa test` cases pass). `AU-3` access-log configuration is present in Terraform without a separate Conftest gate.
3. GitHub Actions is fail-closed for the three Rego controls against committed plans (no live Terraform regeneration in this public mirror). A green PR merges; a red PR or empty plan is blocked.
4. Cosign signs `evidence.tar.gz`. `./verify-evidence.sh evidence.tar.gz` prints `CHAIN INTACT`.
5. CloudTrail and Security Hub ran once as NIST 800-53 Rev. 5 evidence, then were destroyed the same day.
6. OSCAL names the four demonstrated controls and links each to that signed bundle.

## Proof

- Source: six-week compliance-as-code pipeline (`engineering/compliance-pipeline/`)
- Green PR: original private challenge PR #2
- Red PR: original private challenge PR #3
- Week 4 sign: original private challenge PR #4
- Week 5 monitor: original private challenge PR #5
- Policy tests: `opa test policies/ -v` → 9/9 (including fail-closed `{}` plan structure checks)
- Evidence: `./verify-evidence.sh evidence.tar.gz` → `CHAIN INTACT`
- OSCAL: `trestle validate` on `oscal/component-definitions/my-pipeline/component-definition.json` and `oscal/profiles/grc-pipeline-profile/profile.json` → `VALID`

OSCAL validation proves structure. It does not prove that a link resolves. Traversal is a separate check: SC-28 → `../../../evidence.tar.gz` → `CHAIN INTACT`.

## Judgment

The profile lists only those four IDs. Week 5 findings are not added as extra controls. A profile is a claim. Extra IDs would be padding.

Limit: the signed bundle is a CI artifact. It is not in git. A reviewer must download it from a successful `grc-gate` run, then run the verify script.

## Next

Add a scheduled check that every OSCAL evidence `href` still resolves and still verifies. Then apply the same pipeline to a second resource type.
