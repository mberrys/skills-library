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
| [`config.json`](config.json) | Shop settings: spreadsheet ID, tab IDs, time zone, client shorthand, defaults. Ships unconfigured, with no shop data |
| [`references/setup.md`](references/setup.md) | The first-run setup the skill follows to fill in `config.json` |
| [`schemas/`](schemas/) | JSON Schemas for the config, a Job Log row, and the per-field resolution record |
| [`templates/sheet/`](templates/sheet/) | Header-only CSVs for the three tabs (`blank/`), a column guide with types and rules (`columns.md`), and a fictional sample shop (`sample/`) |
| [`templates/replies.md`](templates/replies.md) | Reply formats: recorded, question, duplicate, update, dry run |
| [`examples/`](examples/) | Six worked cases, start to finish |
| [`evals/evals.json`](evals/evals.json) | Test prompts with checkable expectations |

## Set it up

The skill ships unconfigured, and it sets itself up the first time you use it.

1. Install the skill folder in Claude and connect the Google Sheets connector.
2. Say `set up print-recorder`, or just give it an order. Because `config.json` still has placeholders, it starts with a welcome from [`references/setup.md`](references/setup.md): what it does, what you need, and a choice of setting up now, seeing a demo on sample data, or getting the sheet template. Setup asks for your sheet link, maps and checks your tabs, proposes statuses and group tags from your data, asks for your client abbreviations, and asks the rest in one message.
3. In Claude Code it saves the filled-in `config.json` itself. In the Claude apps it hands you the file: replace it in your copy of the folder, zip the folder, and upload it again.
4. Try the dry run it suggests. A dry run does every read and check and writes nothing.

No tracker yet? Import the header-only CSVs in `templates/sheet/blank/` as three tabs of one Google Sheet. To change a setting later, ask it ("add SWG as shorthand for Saltwater Grill").

All client names, jobs, and prices in this folder are fictional.
