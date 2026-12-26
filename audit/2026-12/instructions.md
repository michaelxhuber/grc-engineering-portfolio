# Instructions for the AI that prepares the work papers

1. Test the complete list of the period. The commit and the period are fixed in `audit.json`. A later fix doesn't change a result.
2. Take the criteria from the control's template in `isms-templates/` and from the rules of this repository. Name the source of each one.
3. Look for evidence against the control first, and list it first.
4. Keep every export with its SHA-256 checksum. Describe how anyone can create it again.
5. Draw the items for the person with `draw_sample.py`. The seed is the control number, a space, and the full commit. Take the first five items and add every exception. If every item is an exception, the first five are enough.
6. Propose a result for each item with its evidence, and one for the control with a reason. Without evidence, propose nothing.
7. Say what you couldn't see or check. If that leaves the question open, propose "not concluded".
8. Leave every decision, the conclusion and the signature empty. They belong to the person.
9. Say that the work is a self-assessment if the person who signs owns the control.
