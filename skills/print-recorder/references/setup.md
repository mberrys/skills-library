# First-run setup

Run this when `config.json` still holds `REPLACE_ME`, or when the user asks to set up, reconfigure, or "add my shop's details" to print-recorder. The goal is a filled-in `config.json` that the user saves into the skill folder. Do not record any job until it is saved.

## 0. Welcome

On first run, before any setup question, greet the user with this, adapted to their wording:

```
Welcome to print-recorder. It turns print orders ("300 menus for Harbor Light Café, Friday", or a pasted client email) into checked rows in your Google Sheet job tracker. It matches the client and looks up the price in your sheet, works out the deadline, and asks you only when something is missing. Nothing is written until the row is complete.

It isn't set up for your shop yet. You'll need:
- a Google Sheet with a Job Log, a Print Prices tab and a Client List (I can give you a template)
- the Google Sheets connector turned on

How do you want to start?
1. Set it up with my sheet, about 5 minutes (Recommended)
2. Show me a demo first, on sample data
3. Give me the sheet template
```

If the user arrived with an order, say you'll come back to it once setup is done, and keep the order to run as the first dry run in step 8.

- **1:** go to step 1.
- **2:** run the demo below, then offer setup.
- **3:** give them the three header-only CSVs in `templates/sheet/blank/`, the import steps from `templates/sheet/README.md`, and `templates/sheet/columns.md`, then wait for their sheet link and go to step 1.

### Demo

Use the fictional shop in `templates/sheet/sample/` and its `config.json`, with no connector calls and nothing written. Read the CSVs as the live sheet, set "today" to Wednesday 2026-10-21, 10:15 AM Pacific, and run [`examples/02`](../examples/02-pasted-email-combined.md) as a dry run: show the pasted email, the one question the skill asks, and the row it would write. Then offer one more of their choice (a price learned from past jobs, `examples/03`; a duplicate, `examples/04`; or their own made-up order against the sample clients). Say plainly that it is sample data.

The shipped `config.json` is unconfigured: `REPLACE_ME` marks values only the user can give, and the rest are starting defaults to confirm. `templates/sheet/sample/config.json` shows a filled-in config for the fictional sample shop.

## 1. Find the sheet

Ask for the Google Sheet link. If they don't have a tracker yet, point them to `templates/sheet/blank/`: import the three CSVs as three tabs of one new sheet and send the link.

Take the spreadsheet ID from the link: the segment after `/d/`, up to the next slash. → `spreadsheet_id`

## 2. Map the tabs

Call `get_spreadsheet` with `fields: ["sheets.properties"]`. If the call fails, tell the user to connect the Google Sheets connector and stop.

For each of the three roles, pick the tab whose name matches best and show the mapping in one list:

```
Job Log      → "{tab name}" (sheet_id {id})
Print Prices → "{tab name}" (sheet_id {id})
Client List  → "{tab name}" (sheet_id {id})
```

Never guess when two tabs fit one role equally well: ask. If a role has no matching tab, say which one is missing and point to `templates/sheet/blank/`. → `tabs.*.name`, `tabs.*.sheet_id`

## 3. Check the columns

Read row 1 of each tab and compare it with `templates/sheet/blank/` and `templates/sheet/columns.md`. The Job Log must have exactly `ID, Job, Client, Size, Quantity, Cost per, Done, Paper Type, Promised, Rcvd` in columns A to J, because the skill reads, writes and formats by column position. Print Prices must have `Print Job, Client, Size, Paper Type, Price per` in A to E. The Client List needs a `Name` column; `GRP` is optional.

If a header differs, stop and show the difference. The fix is to rename or reorder the sheet's columns to match. A different layout would mean editing every range and column letter in SKILL.md, not just its column lists, so don't suggest that unless the user asks.

## 4. Read the data and draft proposals

Read the Client List and the last ~120 Job Log rows. Don't ask anything yet; draft a proposal for each key:

- `done_statuses`: the distinct values in column G.
- `default_done_status`: the status most new rows start with (often `Not started`).
- `completed_statuses`: the statuses that look finished (`Done`, `Picked up`, `Paid` and the like).
- `group_tags`: the distinct values in `GRP`.
- `billing_add_ons`: words like Laminated or Mounted that appear in Job titles.
- `client_shorthand`: leave it for the user to supply. You may suggest initials for clients with three or more words. Every entry must point at a name exactly as it appears in the Client List.
- `ambiguous_shorthand`: any abbreviation that fits two or more names. Each entry needs at least two names.
- `client_defaults`: only what the user states ("Harbor Light menus are always 8.5x11 Smooth cover"). Never fill these from history.

If the tabs have no data rows yet (a new sheet from the templates), skip the proposals and ask for these values directly in step 5.

## 5. Ask everything in one message

Put every proposal and open question into one message, with a recommended answer for each, so the user can reply "all good" or correct a few lines:

- The step 4 proposals, and a request for their client abbreviations and any client defaults.
- `timezone`: an IANA name such as `America/Los_Angeles`. Recommend the one the user's messages or the sheet's locale suggest.
- `default_promise_time` for a date-only deadline, in `4:00 PM` form. Recommend `4:00 PM`.
- `duplicate_window_days`: recommend 30.
- `recent_rows_to_scan`: recommend 120.
- `shop_name`: optional.

## 6. Build and check the config

Fill every key, and confirm the starting defaults rather than keeping them silently. Check the result against `schemas/config.schema.json` and show it to the user in one code block.

## 7. Save it

- **Claude Code, or any setup where the skill folder is writable:** write `config.json` in place and say so.
- **Claude apps, where uploaded skills are read-only:** give the user the file and these steps: replace `config.json` in their copy of the `print-recorder` folder, zip the folder, and upload it again in Claude's settings under Skills, replacing the old version.

## 8. Test

Suggest a dry run against a real client: `dry run: log 10 flyers for {a client from their list} for friday`. A dry run reads everything and writes nothing, so it proves the config without touching the sheet.

## Changing settings later

Run only the steps for the part that changed ("add SWG as shorthand for Saltwater Grill", "promise jobs for 5:00 PM now"). Show the changed keys before and after, then save as in step 7.
