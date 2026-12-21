# skills-library

A collection of custom skills for tightly scoped tasks. Each skill lives in `skills/<name>/` with its `SKILL.md` plus any config, schemas, templates, worked examples, and evals it needs.

| Skill | What it does |
|---|---|
| [print-recorder](skills/print-recorder/) | Records print jobs in a print shop's Google Sheet tracker: resolves client, specs, deadline and price from the live sheet, asks one question only when something is unknown, and never writes a partial row. |

## Using a skill

Copy a skill's folder into your Claude skills (or zip it and upload it in Claude's settings under Skills), then fill in its `config.json` if it has one. Each skill's README says what it needs.
