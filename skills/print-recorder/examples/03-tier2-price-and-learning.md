# 03: Tier 2 price, then learning it

**Request**

> NCC bulletins, 200, 5.5x8.5 laid ivory, due thursday at 2

**Resolution**

- Client: NCC → Northside Community Church.
- Promised: "thursday" → 2026-10-22, "at 2" → 2:00 PM. Same-week, not yet passed. Explicit.
- Size, Paper Type, Quantity: Explicit.

**Price lookup**

*Tier 1.* The only Print Prices candidate is "Bulletins / Northside Community Church / 5.5x8.5 / Laid ivory" with price `same as menus cost`. Text is not a usable price, so there are no candidates. Go to Tier 2.

*Tier 2.* Job Log rows for the same client, size and paper:

| ID | Job | Normalized name | Price | Rcvd |
|---|---|---|---|---|
| 708 | Bulletins — Harvest Sunday | bulletin | $0.25 | 2026-10-14 |
| 704 | Bulletins | bulletin | $0.22 | 2026-09-23 |
| 703 | Bulletins | bulletin | $0.22 | 2026-09-16 |

All three match the order's name after stripping the descriptor, and they disagree. Cost per is **Probable**.

**Consolidated question**

```
Before I log Bulletins for Northside Community Church (200 × 5.5x8.5 Laid ivory, due Thursday 2026-10-22 2:00 PM), which price?
  1. $0.25: last billed on #708, 2026-10-14 (Recommended)
  2. $0.22: last billed on #704, 2026-09-23
```

**Answer:** 1.

**Row appended**

```json
[[713, "Bulletins", "Northside Community Church", "5.5x8.5", 200, "$0.25", "Not started", "Laid ivory", "2026-10-22 2:00 PM", "2026-10-21"]]
```

**Learning.** The price came from the user's answer, so after the row is verified:

1. Re-read Print Prices. No row with Bulletins / Northside Community Church / 5.5x8.5 / Laid ivory / $0.25. (The text-price row doesn't count.)
2. Append `["Bulletins", "Northside Community Church", "5.5x8.5", "Laid ivory", "$0.25"]`.
3. One `update_spreadsheet` call: `sortRange` on the Print Prices sheetId, `startRowIndex: 1`, columns 0–5, sort by column 1 then 0 ascending, plus `CURRENCY` format on column E.

The existing text-price row stays. The skill never edits catalog rows unless asked.

**Reply**

```
Logged #713: Bulletins for Northside Community Church, 200 × 5.5x8.5 Laid ivory, due Thursday 2026-10-22 2:00 PM.
Cost per $0.25 from your answer.
Added Bulletins / Northside Community Church / 5.5x8.5 / Laid ivory at $0.25 to Print Prices.
https://docs.google.com/spreadsheets/d/{spreadsheet_id}/edit
```
