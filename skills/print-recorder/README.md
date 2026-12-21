# print-recorder

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/images/print-recorder-hero-dark.png">
  <img src="../../docs/images/print-recorder-hero-light.png" alt="A pasted client email asking for 60 and 40 table tents becomes one Job Log row: number 713, 100 table tents for Saltwater Grill, $0.35 each, due Monday 4:00 PM." width="100%">
</picture>

A Claude skill that records print jobs in a print shop's Google Sheet job tracker without guessing. It turns a request like "log 300 HLC menus for friday", or a pasted client email, into one verified row with the right client, specs, deadline, and price, and asks one question only when a value can't be determined.

## What it does

- **Labels every field by where its value came from.** Each field is Explicit, Defaulted, Probable, or Missing. Only Probable and Missing fields reach the user, in one consolidated question.
- **Prices from the shop's own history.** It checks the Print Prices catalog first, then past jobs for the same client, size, and paper. It never borrows a price from another client.
- **Saves settled prices.** A price settled from history or from the user's answer is added to the catalog, so the next order matches directly.
- **Guards the log.** It computes IDs from the live sheet, checks for duplicates, re-reads every write, and never writes a partial row.
- **Reads dates the way front-counter staff do.** "Friday" means the next Friday, a date-only deadline means 4:00 PM, and an unknown time is never written as midnight.

## How an order flows

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/images/print-recorder-flow-dark.png">
  <img src="../../docs/images/print-recorder-flow-light.png" alt="Three steps: the pasted email; the one question the skill asks about size and paper; and the confirmation that job 713 was logged with 60 plus 40 combined to 100." width="100%">
</picture>

1. Read the Job Log and the Print Prices tab.
2. Parse the request into Job, Client, Quantity, Size, Paper Type, Promised, add-ons and notes.
3. Resolve the client (shorthand like `HLC` maps to a name in the Client List; group tags never count as clients).
4. Look up the price: catalog first, then job history.
5. Apply date and status defaults and build the full row.
6. Ask one question covering every Probable or Missing field, with a recommended answer first.
7. Run the preflight checks and the duplicate check.
8. Append the row, re-read it, and fix any cell that didn't land.
9. Save a learned price to the catalog.
10. Reply with the job ID, the key fields, and where the price came from.

## Set it up

The skill ships unconfigured, and it sets itself up the first time you use it. The [repo README](../../README.md#print-recorder) has the full walkthrough.

1. Install the skill folder in Claude and connect the Google Sheets connector.
2. Say `set up print-recorder`, or just give it an order. Because `config.json` still has placeholders, it starts with a welcome from [`references/setup.md`](references/setup.md): what it does, what you need, and a choice of setting up now, seeing a demo on sample data, or getting the sheet template. Setup asks for your sheet link, maps and checks your tabs, proposes statuses and group tags from your data, asks for your client abbreviations, and asks the rest in one message.
3. In Claude Code it saves the filled-in `config.json` itself. In the Claude apps it hands you the file: replace it in your copy of the folder, zip the folder, and upload it again.
4. Try the dry run it suggests. A dry run does every read and check and writes nothing.

No tracker yet? Import the header-only CSVs in `templates/sheet/blank/` as three tabs of one Google Sheet. To change a setting later, ask it ("add SWG as shorthand for Saltwater Grill").

## The sheet

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/images/print-recorder-job-log-dark.png">
  <img src="../../docs/images/print-recorder-job-log-light.png" alt="Job Log tab showing jobs 709 to 713. The new row, 713, is highlighted with three notes: quantity combined from two line items, price taken from the catalog, deadline set to 4:00 PM." width="100%">
</picture>

Three tabs in one Google Sheet. Header-only CSVs for each are in [`templates/sheet/blank/`](templates/sheet/blank/), and [`columns.md`](templates/sheet/columns.md) gives every column's type, format and rules.

| Tab | Columns | Used for |
|---|---|---|
| Job Log | `ID, Job, Client, Size, Quantity, Cost per, Done, Paper Type, Promised, Rcvd` (A to J) | One row per job. The skill appends and edits here. |
| Print Prices | `Print Job, Client, Size, Paper Type, Price per` (A to E) | The price catalog. Read on every order, and added to when a price is settled. |
| Client List | `Name, Address, Email, GRP, Last Edited, Phone, Point of Contact` | Client names and group tags. A row is added only for a brand-new client. |

## Settings

Everything shop-specific lives in [`config.json`](config.json), which setup fills in. [`schemas/config.schema.json`](schemas/config.schema.json) defines it.

| Key | What it holds |
|---|---|
| `spreadsheet_id`, `tabs` | Which sheet and which tab plays each role |
| `timezone`, `default_promise_time` | How dates are read and what time a date-only deadline gets |
| `done_statuses`, `default_done_status`, `completed_statuses` | The shop's job statuses, the one new jobs start with, and the ones that mean finished |
| `billing_add_ons` | Finishing that changes the price, such as Laminated or Mounted |
| `client_shorthand`, `ambiguous_shorthand`, `group_tags` | Abbreviations, abbreviations that fit more than one client, and group names that are not clients |
| `client_defaults` | Documented size and paper for a client's regular job, only as stated by the shop |
| `duplicate_window_days`, `recent_rows_to_scan` | How far back the duplicate check looks |

## Structured data

| File | Describes |
|---|---|
| [`schemas/job-row.schema.json`](schemas/job-row.schema.json) | One Job Log row as written: types, formats, and the date patterns |
| [`schemas/field-resolution.schema.json`](schemas/field-resolution.schema.json) | The parsed request, with each field's value, source and state, and the options offered |
| [`schemas/config.schema.json`](schemas/config.schema.json) | The settings file |

## Templates

- [`templates/sheet/blank/`](templates/sheet/blank/): header rows for the three tabs.
- [`templates/sheet/columns.md`](templates/sheet/columns.md): the column guide.
- [`templates/sheet/sample/`](templates/sheet/sample/): a fictional shop with 12 jobs, 7 catalog prices, 6 clients and its own config. The demo, the examples and eight of the ten evals run on it.
- [`templates/replies.md`](templates/replies.md): reply formats for a recorded job, a question, a duplicate, an edit, and a dry run.

## Worked examples

Each starts from the sample shop on Wednesday 2026-10-21.

| # | Request | What it shows |
|---|---|---|
| [01](examples/01-shorthand-tier1-price.md) | `log 300 HLC menus for friday` | Shorthand, a documented default, a catalog price |
| [02](examples/02-pasted-email-combined.md) | A pasted email with two line items | Combining quantities; "same as last time" is a question, not a default |
| [03](examples/03-tier2-price-and-learning.md) | Bulletins with no usable catalog price | Choosing between past prices, then saving the answer to the catalog |
| [04](examples/04-duplicate.md) | An order already in the log | The duplicate check |
| [05](examples/05-update-existing.md) | `fix the quantity on #711` | A one-cell edit |
| [06](examples/06-dry-run-ambiguous.md) | `dry run: BD postcards` | An abbreviation that fits two clients, and dry-run output |

## Evals

[`evals/evals.json`](evals/evals.json) has 10 eval prompts, each with written pass criteria: the six examples, a group name used as a client, a deadline in the past, the first-run welcome, and the demo.

## Folder layout

```
print-recorder/
  SKILL.md              instructions Claude follows
  config.json           shop settings, unconfigured until setup
  references/setup.md   welcome, demo and setup
  schemas/              JSON Schemas
  templates/            sheet layouts, column guide, sample shop, reply formats
  examples/             worked cases
  evals/evals.json      evals
```

All client names, jobs, and prices in this folder are fictional.

