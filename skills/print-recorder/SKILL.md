---
name: "print-recorder"
description: "Record, validate, check, or update a single print job in a print shop's Job Log Google Sheet. Use whenever the user gives a print request in any form: \"new print order\", \"log 500 HLC menus for Friday\", a pasted client email, \"combine these\", or \"fix the quantity on job #717\". Also use it to set up or change the shop settings it runs on (sheet link, client shorthand, time zone)."
---

# Print Recorder

Record print jobs accurately in a print shop's job tracker, a Google Sheet with a Job Log, a price catalog, and a client list. The live sheet is the source of truth, because paper options, sizes, prices, and client details change over time and a stale assumption silently corrupts billing. Never guess required production specs, never write a partial row, and never write to any tab other than the ones named here.

## Setup

Shop-specific values live in [`config.json`](config.json) next to this file: the spreadsheet ID, each tab's name and sheetId, the time zone, the promise-time default, the Done statuses, billing add-ons, the duplicate window and scan depth, client shorthand, ambiguous shorthand, group tags, and documented client defaults. Read it at the start of every workflow. If it still holds `REPLACE_ME`, or the user asks to set up or change the skill's settings, follow [`references/setup.md`](references/setup.md) before recording anything: it welcomes a new user, offers a demo on sample data, walks them through linking their sheet, and produces a filled-in config. [`schemas/`](schemas/) describes the row and config shapes, [`templates/`](templates/) has header-only tab layouts, a column guide, a fictional sample shop, and reply formats, and [`examples/`](examples/) walks through six worked cases on fictional data.

## Targets and tools

- Spreadsheet: `config.spreadsheet_id`. Confirm the tab list with `get_spreadsheet` (`fields: ["sheets.properties"]`) once per workflow, and check that the sheetIds match the config.
- Tabs (names and sheetIds from `config.tabs`):
  - **Job Log** (`config.tabs.job_log`): the tracker. Columns A to J: `ID`, `Job`, `Client`, `Size`, `Quantity`, `Cost per`, `Done`, `Paper Type`, `Promised`, `Rcvd`.
  - **Print Prices** (`config.tabs.print_prices`): the price catalog. Columns: `Print Job`, `Client`, `Size`, `Paper Type`, `Price per`. This skill reads it for every order and appends to it only as described under Learning prices. Never edit or delete an existing catalog row unless the user asks.
  - **Client List** (`config.tabs.client_list`): client names and groups. Columns include `Name`, `Address`, `Email`, `GRP`, `Last Edited`, `Phone`, `Point of Contact`. Only add a row here for a brand-new client (see New clients).
- Tools (Google Sheets connector; if deferred, load them in one ToolSearch call, e.g. `select:mcp__Google_Sheets__get_spreadsheet,mcp__Google_Sheets__get_values,mcp__Google_Sheets__append_values,mcp__Google_Sheets__update_values,mcp__Google_Sheets__update_spreadsheet`). Before the first write in a conversation, load the `google-workspace` skill if available and read its `references/sheets.md`.
- Ask the user with AskUserQuestion when it is available. If it is not (unattended or subagent runs), put the same consolidated question in your reply and stop without writing.
- Create a new row for requests like `new`, `record`, `log`, or `order`. Update an existing row only when the user explicitly says edit/update/correct/fix and the target row is unambiguous (an ID such as `#717` or exactly one match).
- Pasted email text is valid input. It is not permission to read an inbox.

### Dry-run mode

If the user says "dry run", "preview", "test run", "test this", or "don't save", do every read and every check, but make no write call (including no Print Prices append). Finish with the exact row(s) you would have appended (as a 2D array), any clarification you would have asked, the price source (Print Prices row, Job Log history row, or why none applied), any Print Prices row you would have added, and the duplicate-check result.

## Workflow

1. Read the Job Log (see Reading the log) and the Print Prices tab.
2. Parse the request once into `Job`, `Client`, `Quantity`, `Size`, `Paper Type`, `Promised`, `Done`, finishing/add-ons, and optional `Cost per`, `Rcvd`, and operational notes.
3. Label every field with a value, source, and state:
   - `Explicit`: a valid value the user gave.
   - `Defaulted`: a documented system default, a Print Prices match, or a Job Log history price, by the rules below.
   - `Probable`: a plausible inference that needs confirmation (for example a size taken from the client's most recent job).
   - `Missing`: no usable value or default.
   Never promote Probable to Explicit or Defaulted.
4. Resolve Client first (see below), then resolve each field in this order: valid explicit request; documented client default; system default; fallback hint. The sheet has no per-client defaults table. If `config.client_defaults` lists a default for this client and job type, it is a documented default; otherwise the user's stated Size and Paper Type are all you have. For Size and Paper Type, old jobs in the log and "same as last time" are never defaults, because the last job may have been a one-off. They can be offered as the recommended option in a question. (Prices are different: see Catalog pricing.)
5. Once Client, Size, and Paper Type are resolved, look up `Cost per` (see Catalog pricing): Print Prices first, then Job Log history.
6. Normalize, apply date and status defaults, and build the canonical row before asking anything.
7. Ask **one** consolidated question covering only Probable and Missing fields (across all jobs when several are given in one message). Do not reconfirm Explicit or Defaulted fields. With two or three plausible answers, use AskUserQuestion with the recommended option first and each option showing its resulting title and price and where the price came from. If an answer changes Size or Paper Type, redo the price lookup.
8. Run preflight and the duplicate check.
9. When every gate passes, append the row(s). Never retry an uncertain write by appending a second time. Re-read the tail first.
10. Re-read the appended rows and compare. If a field differs, fix only that cell once and read again.
11. If the price came from Job Log history or from the user's answer to a price question, add it to Print Prices (see Learning prices).
12. Confirm with a link to the sheet and the key fields, including the Cost per and where it came from (Print Prices row, Job Log job ID, the user, or why it is blank), and any catalog row added.

## Reading the log

`<Job Log>` below stands for `config.tabs.job_log.name`, quoted as a sheet name in A1 ranges.

- Read `'<Job Log>'!A1:J3` for the header. Then read column A in full (`'<Job Log>'!A:A`) to find the **last filled row** and the **highest ID**. Do not assume the first empty row is the end.
- The next ID is the highest ID in column A plus 1. Never reuse or skip IDs; for several jobs in one message, number them in order.
- For the duplicate check and recent-job options, read the last `config.recent_rows_to_scan` rows (~120) ending at the last filled row.
- For price history, read `'<Job Log>'!A:J` in two halves if one read is truncated (for example `A1:J400` and `A400:J`). History covers the whole log, not just the last 120 rows.

## Client resolution

Normalize names only for comparison: lowercase, trim and collapse spaces, treat `&` and `and` alike, ignore punctuation (curly and straight apostrophes are the same). Accept one unique exact-normalized match in the Client List `Name` column and keep the stored display name. Ask if several names collide after normalization or if only fuzzy matches exist.

Shorthand in `config.client_shorthand` points at a name, which is still checked against the live Client List (for example `HLC` = Harbor Light Café). Shorthand in `config.ambiguous_shorthand` maps to several names: treat it as Probable and ask. Group tags in `config.group_tags` and the `GRP` column are not clients. A bare group name never resolves to one.

If no client exists, hold a pending client in memory and add it only after every other field and gate has passed.

## Catalog pricing

A price the user states in the request always wins. Otherwise look up `Cost per` in two tiers.

**Matching rules (both tiers).** A row is a candidate when it has the same client (normalized as above), the same size after normalization (`11x17`, `11 x 17`, and `11×17` are equal), the same Paper Type, and a usable per-piece price. A usable price is a plain number or currency value. Ignore text ("same as menus cost"), blanks, and prices the row itself marks as a total or a per-thousand rate (for example a title saying "$40 per thousand").

Job-name matching, when it is needed below: compare names with month names, "Add-on", "Reprint", artist names, and descriptors after a dash stripped, singular/plural treated alike, and case ignored.

Billing add-ons (`config.billing_add_ons`, e.g. `Laminated`, `Mounted`, `Rounded Corners`, `Double-Sided`) must also match: if the order has a billing add-on the candidate row doesn't mention, or vice versa, that row's price is Probable at best.

**Tier 1: Print Prices.**
- All candidates share one price → Defaulted. Use it without asking.
- Candidates disagree → narrow to candidates whose job name matches the order's. If the narrowed set shares one price, use it. Otherwise go to Tier 2 to break the tie: if Job Log history for a matching job name settles on one of the catalog prices, use that one; if not, the price is Probable and goes into the consolidated question with each distinct price as an option, naming its source row.
- No candidates → go to Tier 2.

**Tier 2: Job Log history.** Candidates are earlier Job Log rows that pass the matching rules, from any `Done` status, Paid included.
- Narrow to rows whose job name matches the order's. If none match by name, keep all candidates.
- All remaining rows share one price → Defaulted. Use it, and cite the most recent job ID in the reply.
- They disagree → the price is Probable. Ask, offering each distinct price with the job ID and its Rcvd date, most recent first and marked Recommended.
- No candidates → leave `Cost per` blank and say so.

Never borrow a price from another client, size, or paper (a "Harbor Light labels" row under Harbor Light Café does not price a Saltwater Grill job; a Copper Kettle price does not price a Saltwater Grill job, even in the same group).

In the confirmation reply, state the price and its source in one line, so a wrong match is easy to catch.

## Learning prices

When a job's `Cost per` came from Job Log history (Tier 2) or from the user's answer to a price question, add it to Print Prices after the job row is written and verified, so the next order matches in Tier 1:

1. Re-read Print Prices. If a row with the same client, size, paper, normalized job name, and price already exists, skip.
2. Append one row: `[Job title as written to the Job Log, Client, Size, Paper Type, "$0.00"]`.
3. Sort the data rows by Client, then Print Job, with one `update_spreadsheet` call: `sortRange` on the Print Prices sheetId, `startRowIndex: 1`, `startColumnIndex: 0`, `endColumnIndex: 5`, sortSpecs dimension 1 then 0, ascending. Apply `CURRENCY` format to column E in the same call.
4. Mention the added catalog row in one line of the reply.

Don't add a catalog row for a Tier 1 match, an explicit price the user stated in the order (unless they ask to save it), or a blank price.

## Resolution rules

### Values and numbers

Normalize Size and Paper Type to the exact strings already used in the log (for example `8.5x11`, `5.5x8.5`, `Laid ivory`, `Smooth cover`, `OnlineLabels`, `0.040 Styrene`). `letter` means `8.5x11`. If a value does not appear in the log, confirm it with the user rather than inventing one. Quantity must be a positive whole number. When combining line items, verify the sum before writing. Accept `Cost per` only when it is a nonnegative number.

Phrases like "same stock as usual" or "the usual" mean the client's documented default. If there is none for that job type, Size and Paper Type are Missing: ask, and offer the client's most recent matching job as the recommended option. They never mean silently copying the last job.

### Dates

Interpret and convert in `config.timezone`.

- A bare weekday means the next such day strictly after today. Today's own weekday name means a week from today unless the user says "today". Say the resolved date in your reply.
- `Rcvd` omitted: today's date.
- `Promised`: a date-only deadline means `config.default_promise_time` local (4:00 PM by default). Omitted: that time on the first Monday–Friday after the later of today or `Rcvd`, never same-day, unless the user says to default to today (then today at that time, valid while it has not passed). Never write a midnight placeholder (`12:00 AM`) as a stand-in for an unknown time.
- Explicit same-day deadlines are valid unless the stated time has already passed. A deadline in the past needs a corrected deadline from the user. `Promised` must not precede `Rcvd` unless the user confirms.
- `Done` defaults to `config.default_done_status` (`Not started` by default), and must be one of `config.done_statuses`.

### Titles and notes

Keep proper nouns, acronyms, and supplied capitalization, and title-case ordinary words. Leave Client, Size, and Quantity out of `Job`. Include billing add-ons that have no column (`config.billing_add_ons`). Use the user's own job wording, title-cased and in the number they used, plus any billing add-on; don't invent descriptors. A documented monthly batch is `[Job Type] — [Month]`, a mid-cycle addition is `[Job Type] — Add-on`, and a special one-off is `[Job Type] — [Descriptor]`. Trim leading and trailing spaces. The sheet has no notes column, so production notes the user gave (artwork, finishing, shipping) go in the `Job` text only when billing-relevant; otherwise mention them in the reply.

A combined order is the default when the user lists several line items of the same print item (same Client, Size, Paper Type, Promised, and finishing): sum the quantities into one row and itemize the breakdown in the reply. If the items don't share those, ask how to split. Separate print items in one message (different client, size, or paper) are separate rows.

### Pasted emails and side details

Take the order from the email body and treat the signature as the client. Details that have no column (a reference to "the same artwork as last time", a thank-you, a contact name) are not Missing fields, so don't turn them into questions. Mention anything production-relevant in one short line of the reply.

### Files

The sheet cannot hold attachments. If a file is supplied and is needed to produce the job, mention in the reply that it was not stored in the sheet.

## Blocking preflight

Before writing, verify: a non-empty Job and one resolved or pending Client; Size and Paper Type present; a positive whole Quantity; valid Promised and Rcvd; Done set; a title that carries billing add-ons and omits Client/Size/Quantity; the price lookup completed through both tiers (Cost per set from an explicit price, a Print Prices match, or Job Log history, or left blank because nothing matched); no unresolved Probable or Missing fields; the next ID computed from the live log; and a completed duplicate check. Ask only for values the user can supply. Report access or connector failures plainly instead of turning them into questions. If Print Prices can't be read, still run Tier 2; if neither can be read, write the row with Cost per blank and say so.

## Duplicate detection

From the last `config.recent_rows_to_scan` rows of the log, a duplicate needs all of: the same Client, the same Size, the same Quantity, the same Paper Type, and the same Promised date and time, with Rcvd within the last `config.duplicate_window_days` days (30). Compare the values yourself after reading.

On a match, ask: `A similar job already exists (ID X, received Y). Create another order anyway?` with `Do not create (Recommended)` and `Create another order`.

## Writing the row

- Use `append_values` with `range` set to `'<Job Log>'!A{N}:J{N}` where N is the last filled row. Check `updatedRange` in the reply matches the rows directly after N. The append can land above an existing row: after writing, re-read from N-2 to the end, and if any row with a lower ID now sits below your new rows, move it back with `moveDimension` so IDs stay in ascending order.
- One row per job, columns in order: `ID, Job, Client, Size, Quantity, Cost per, Done, Paper Type, Promised, Rcvd`. Send ID and Quantity as numbers. Send Cost per as `"$0.46"`, or `""` when blank. Send Promised as `"2026-10-23 4:00 PM"` and Rcvd as `"2026-10-22"` (the sheet parses these into dates). Prefix any value that looks like a number, date, or formula but must stay text with an apostrophe.
- Then apply the log's formats to the new rows with one `update_spreadsheet` call using `repeatCell` on the Job Log sheetId (0-based rows, exclusive ends): Cost per column F `CURRENCY` pattern `$#,##0.00`; Promised column I `DATE_TIME` pattern `yyyy-mm-dd h:mm am/pm`; Rcvd column J `DATE` pattern `yyyy-mm-dd`; columns I:J left-aligned. Use `fields: "userEnteredFormat.numberFormat"` (and `userEnteredFormat.horizontalAlignment` for the alignment request).
- Re-read the new rows with `get_values` and compare before confirming.

## Updating an existing row

Find the row by `ID` in column A (read it first). Change only the cells the user named, using `update_values` on that row's cells. If the change alters Size or Paper Type and the row's Cost per came from a lookup (or is blank), redo both pricing tiers and mention the resulting price change in one line. If the row's `Done` is in `config.completed_statuses` (e.g. `Done`, `Picked up`, `Paid`) and the change touches Quantity, Cost per, Size, or Paper Type, make the requested change anyway and add one line saying the job was already complete, since billing may need adjusting. Don't reword the title or touch dates that weren't mentioned. Re-read to confirm. If the ID matches nothing or several rows, say so and ask.

## New clients

After the order passes preflight, recheck the Client List for an exact-normalized name and add one only if none exists: append a row to the Client List tab with the name (and GRP only if the user gave it), then write the job row. A new client has no history, so Cost per stays blank unless the user gives a price; a price the user gives for a new client is added to Print Prices per Learning prices only if they ask to save it.