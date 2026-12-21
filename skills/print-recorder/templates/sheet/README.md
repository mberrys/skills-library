# Sheet templates

Blank layouts for the three tabs print-recorder reads, filled with **fictional** sample rows. Every client, job, and price here is made up.

| File | Tab | Notes |
|---|---|---|
| `job-log.csv` | Job Log | Columns A to J in the order the skill writes them. IDs ascend with no gaps. |
| `print-prices.csv` | Print Prices | Sorted by Client, then Print Job. Row 5 shows a text price the skill must ignore. |
| `client-list.csv` | Client List | `GRP` holds group tags, which are never clients. |

To start a new tracker: import each CSV into its own tab of one Google Sheet (File → Import → Insert new sheet), delete the sample rows, then put the spreadsheet ID and each tab's `sheetId` (the `gid=` number in the tab's URL) into `../../config.json`.

Formats the skill applies to new rows: Cost per `$#,##0.00`, Promised `yyyy-mm-dd h:mm am/pm`, Rcvd `yyyy-mm-dd`, Promised and Rcvd left-aligned.

The worked examples in `../../examples/` all start from this data, with "today" set to Wednesday 2026-10-21, 10:15 AM Pacific.
