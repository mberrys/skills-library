# 01: Shorthand client, Tier 1 price

**Request**

> log 300 HLC menus for friday

**Field resolution**

| Field | Value | Source | State |
|---|---|---|---|
| Client | Harbor Light Café | `config.client_shorthand.HLC`, confirmed in Client List | Explicit |
| Job | Menus | user | Explicit |
| Quantity | 300 | user | Explicit |
| Size | 8.5x11 | `config.client_defaults["Harbor Light Café"].Menus` | Defaulted |
| Paper Type | Smooth cover | same | Defaulted |
| Cost per | $0.46 | Print Prices row "Menus / Harbor Light Café / 8.5x11 / Smooth cover", one candidate | Defaulted |
| Promised | 2026-10-23 4:00 PM | "friday" = next Friday after Wed 10-21; date-only → 4:00 PM | Explicit |
| Rcvd | 2026-10-21 | omitted → today | Defaulted |
| Done | Not started | system default | Defaulted |

Nothing is Probable or Missing, so no question.

The title is plain `Menus`, not `Menus — October`: the user gave no month, and the skill doesn't invent descriptors.

Size and Paper Type are Defaulted only because the config documents them. Without that entry they would be Missing, and #707 (the October menus) would be offered as the recommended option, not copied.

**Duplicate check:** no Harbor Light Café row in the last 120 with 300 × 8.5x11 Smooth cover promised 2026-10-23 4:00 PM. (#707 is promised 2026-10-02.) Pass.

**Row appended**

```json
[[713, "Menus", "Harbor Light Café", "8.5x11", 300, "$0.46", "Not started", "Smooth cover", "2026-10-23 4:00 PM", "2026-10-21"]]
```

**Reply**

```
Logged #713: Menus for Harbor Light Café, 300 × 8.5x11 Smooth cover, due Friday 2026-10-23 4:00 PM.
Cost per $0.46 from Print Prices (Menus row).
https://docs.google.com/spreadsheets/d/{spreadsheet_id}/edit
```

No catalog row is added: the price was a Tier 1 match.
