# 02: Pasted email, combined line items

**Request**

> Hi! Could we get 60 table tents for the patio and another 40 for the bar? Same as last time. Need them Monday if possible.
> Thanks so much,
> Dana
> Saltwater Grill

**Parse**

- Client from the signature: Saltwater Grill (exact match in Client List).
- Two line items of the same print item, same client, same deadline, same finishing → one combined row: 60 + 40 = **100**.
- "Monday" → 2026-10-26 4:00 PM.
- "Same as last time" is not a default. Size and Paper Type are **Missing**.
- "Dana" and the thank-you have no column, so they are not questions.

**Consolidated question** (only the Missing fields)

```
Before I log Table Tents for Saltwater Grill (100, due Monday 2026-10-26 4:00 PM), I need the size and paper:
  1. 4x6 Smooth cover, as on #712: Table Tents, $0.35 from Print Prices (Recommended)
  2. Something else
```

**Answer:** 1.

Price lookup redone with 4x6 / Smooth cover: one Print Prices candidate, $0.35 → Defaulted.

**Duplicate check:** #712 is 60 × 4x6, promised 2026-10-23. Quantity and Promised differ. Pass.

**Row appended**

```json
[[713, "Table Tents", "Saltwater Grill", "4x6", 100, "$0.35", "Not started", "Smooth cover", "2026-10-26 4:00 PM", "2026-10-21"]]
```

**Reply**

```
Logged #713: Table Tents for Saltwater Grill, 100 × 4x6 Smooth cover, due Monday 2026-10-26 4:00 PM.
Cost per $0.35 from Print Prices (Table Tents row).
Combined 60 patio + 40 bar = 100.
https://docs.google.com/spreadsheets/d/{spreadsheet_id}/edit
```
