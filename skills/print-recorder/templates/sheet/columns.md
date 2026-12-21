# Column guide

What each column holds, its type, and the rules print-recorder enforces. The skill reads and writes the Job Log and Print Prices by column position, so keep their order. The Client List is matched by header.

## Job Log (A to J)

| Col | Header | Type | Rules |
|---|---|---|---|
| A | ID | whole number | Unique and ascending. Next ID = highest ID + 1; the skill never reuses or skips one. |
| B | Job | text | Title-cased job name plus billing add-ons. No client, size or quantity. Batch titles: `{Job Type} — {Month}`, `{Job Type} — Add-on`, `{Job Type} — {Descriptor}`. |
| C | Client | text | Exactly as written in the Client List `Name` column. |
| D | Size | text | Width x height, no spaces, lowercase x: `8.5x11`, `11x17`, `4x6`. |
| E | Quantity | whole number | Greater than 0. |
| F | Cost per | currency `$#,##0.00` | Price per piece, or blank when no price applies. |
| G | Done | text | One of `done_statuses` in `config.json`. |
| H | Paper Type | text | A stock name already used in the log. New names are confirmed with the user first. |
| I | Promised | date-time `yyyy-mm-dd h:mm am/pm` | Local time. Never a midnight placeholder. Not earlier than Rcvd unless the user confirms. |
| J | Rcvd | date `yyyy-mm-dd` | Local date the order came in. |

## Print Prices (A to E)

| Col | Header | Type | Rules |
|---|---|---|---|
| A | Print Job | text | Job title. Rows the skill adds carry the full Job Log title; month and descriptor are ignored when matching. |
| B | Client | text | Exactly as in the Client List. Prices never carry across clients. |
| C | Size | text | Same format as Job Log Size. |
| D | Paper Type | text | Same strings as Job Log Paper Type. |
| E | Price per | currency `$#,##0.00` | Per piece. Text, totals and per-thousand rates are ignored by the lookup. |

Keep the rows sorted by Client, then Print Job. The skill re-sorts after it adds a row.

## Client List

| Header | Type | Rules |
|---|---|---|
| Name | text | Required and unique after ignoring case, extra spaces, punctuation and `&`/`and`. |
| GRP | text | Optional group tag, such as a restaurant group. A tag is never a client. |
| Address, Email, Phone, Point of Contact | text | Optional. The skill never reads or writes them. |
| Last Edited | date | Optional. |

The skill only adds a Client List row for a brand-new client, with Name and, if given, GRP.
