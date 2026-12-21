# 05 — Update an existing row

**Request**

> fix the quantity on #711 to 1200

**Steps**

1. Read column A. Exactly one row has ID 711: Labels / Copper Kettle Bakery / 2x3 / 1000 / $0.12 / In progress.
2. Change only column E of that row with `update_values`: `1200`.
3. Quantity doesn't affect the price lookup, so Cost per stays $0.12.
4. `Done` is In progress, not a completed status, so no billing note.
5. Re-read the row and compare.

**Reply**

```
Updated #711: Quantity 1000 → 1200.
```

If the row had been `Paid`, the reply would add: `#711 was already Paid, so billing may need adjusting.`

If the user had written "fix the labels quantity" with two Copper Kettle label rows open, the skill would list both and ask which one.
