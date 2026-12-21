# Worked examples

Each example starts from the fictional sample sheet in [`../templates/sheet/sample/`](../templates/sheet/sample/), using that folder's `config.json`, with "today" set to **Wednesday 2026-10-21, 10:15 AM Pacific**. The highest ID in the log is 712, so the next new row is 713.

| # | Case | What it shows |
|---|---|---|
| [01](01-shorthand-tier1-price.md) | `log 300 HLC menus for friday` | Shorthand client, documented client default, Tier 1 price, weekday date |
| [02](02-pasted-email-combined.md) | Pasted email with two line items | Combining quantities, "same as last time" is not a default, one consolidated question |
| [03](03-tier2-price-and-learning.md) | Bulletins with no usable catalog price | Ignoring a text price, Tier 2 disagreement, learning the price into Print Prices |
| [04](04-duplicate.md) | An order that already exists | Duplicate check |
| [05](05-update-existing.md) | `fix the quantity on #711` | Updating one cell on a job in progress |
| [06](06-dry-run-ambiguous.md) | `dry run: BD postcards` | Ambiguous shorthand, dry-run output |

The machine-checkable versions of these cases are in [`../evals/evals.json`](../evals/evals.json).
