# Sheet templates

Layouts for the three tabs print-recorder uses.

| Folder | What's in it |
|---|---|
| `blank/` | Header rows only. Import these to start a real tracker. |
| `sample/` | The same headers with a small **fictional** shop's data, plus that shop's `config.json` (no sheet linked). The examples, the evals and the demo all run on it. Every client, job and price is made up. |
| [`columns.md`](columns.md) | What each column holds, its type and format, and the rules the skill enforces. |

To start a tracker: import each CSV in `blank/` into its own tab of one Google Sheet (File → Import → Insert new sheet). Setup then reads the spreadsheet ID and each tab's `sheet_id` for `../../config.json`.

Formats the skill applies to new rows: Cost per `$#,##0.00`, Promised `yyyy-mm-dd h:mm am/pm`, Rcvd `yyyy-mm-dd`, Promised and Rcvd left-aligned.

In `sample/`, "today" is Wednesday 2026-10-21, 10:15 AM Pacific. Row 5 of `print-prices.csv` holds a text price on purpose: the skill must ignore it.
