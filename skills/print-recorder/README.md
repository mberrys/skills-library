# print-recorder

A Claude skill that records print jobs in a print shop's Google Sheet job tracker without guessing. It turns a request like "log 300 HLC menus for friday", or a pasted client email, into one verified row with the right client, specs, deadline, and price, and asks one question only when a value can't be determined.

## What it does

- **Labels every field by where its value came from.** Each field is Explicit, Defaulted, Probable, or Missing. Only Probable and Missing fields reach the user, in one consolidated question.
- **Prices from the shop's own history.** It checks the Print Prices catalog first, then past jobs for the same client, size, and paper. It never borrows a price from another client.
- **Saves settled prices.** A price settled from history or from the user's answer is added to the catalog, so the next order matches directly.
- **Guards the log.** It computes IDs from the live sheet, checks for duplicates, re-reads every write, and never writes a partial row.
- **Reads dates the way front-counter staff do.** "Friday" means the next Friday, a date-only deadline means 4:00 PM, and an unknown time is never written as midnight.

## Files

| Path | What it is |
|---|---|
| [`SKILL.md`](SKILL.md) | The skill's instructions |
| [`config.json`](config.json) | Shop settings: spreadsheet ID, tab IDs, time zone, client shorthand, defaults. Ships with placeholders |
| [`schemas/`](schemas/) | JSON Schemas for the config, a Job Log row, and the per-field resolution record |
| [`templates/sheet/`](templates/sheet/) | CSV layouts for the three tabs, with fictional sample data |
| [`templates/replies.md`](templates/replies.md) | Reply formats: recorded, question, duplicate, update, dry run |
| [`examples/`](examples/) | Six worked cases, start to finish |
| [`evals/evals.json`](evals/evals.json) | Test prompts with checkable expectations |

## Set it up

1. Import the CSVs in `templates/sheet/` into one Google Sheet, one tab each, and clear the sample rows.
2. Fill in `config.json`: the spreadsheet ID, each tab's `sheet_id` (its `gid=`), your time zone, and your client shorthand.
3. Install the skill folder in Claude and connect the Google Sheets connector.
4. Try `dry run: log 10 test flyers for <client> for friday`. A dry run does every read and check and writes nothing.

All client names, jobs, and prices in this folder are fictional.
