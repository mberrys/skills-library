# 06: Dry run with ambiguous shorthand

**Request**

> dry run: 500 BD postcards 4x6 smooth cover, due tuesday

**Resolution**

- `BD` is in `config.ambiguous_shorthand`: Blue Door Books or Blue Door Tavern (BD). Client is **Probable**.
- Promised: "tuesday" → 2026-10-27 4:00 PM.
- Price depends on the client. Blue Door Tavern (BD) has #710, Postcards 4x6 Smooth cover at $0.15 (Tier 2, one price). Blue Door Books has no matching row, so its price would be blank.

**Duplicate check** (for the recommended client): #710 is 500 × 4x6 Smooth cover but promised 2026-10-23. Promised differs. Pass.

**Reply** (no write calls)

```
Dry run, nothing written.

Row (if Blue Door Tavern (BD)): [[713, "Postcards", "Blue Door Tavern (BD)", "4x6", 500, "$0.15", "Not started", "Smooth cover", "2026-10-27 4:00 PM", "2026-10-21"]]
Price source: Job Log #710 (2026-10-20)
Would ask: Which client is BD? Tavern is recommended because it has a matching past job (#710).
  1. Blue Door Tavern (BD): Postcards, $0.15 from Job Log #710 (Recommended)
  2. Blue Door Books: Postcards, no matching price, left blank
Would add to Print Prices: ["Postcards", "Blue Door Tavern (BD)", "4x6", "Smooth cover", "$0.15"]
Duplicate check: no match in the last 120 rows
```

`DOWNTOWN EATS` on its own would never resolve to a client: it is a group tag.
