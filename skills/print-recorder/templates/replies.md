# Reply templates

Fill the `{placeholders}`. Keep each reply to the lines shown, and leave out any line that has nothing to say.

## Job recorded

```
Logged #{id}: {Job} for {Client}, {Quantity} × {Size} {Paper Type}, due {Promised weekday} {Promised}.
{price line}
{Combined: itemize the breakdown, e.g. "Combined 60 patio + 40 bar = 100."}
{Learned: "Added {Job} / {Client} / {Size} / {Paper Type} at {price} to Print Prices."}
{Notes: one line of production details with no column, or "File not stored in the sheet."}
{Sheet link}
```

The price line is one of:

- `Cost per {price} from Print Prices ({Print Job} row).`
- `Cost per {price} from Job Log #{id} ({Rcvd}).`
- `Cost per {price} from your answer.`
- `Cost per {price}, as stated in the order.`
- `Cost per left blank: no matching price.`

## Consolidated question

One question for every Probable and Missing field, across every job in the message. Recommended option first.

```
Before I log {Job} for {Client} ({Quantity}, due {Promised}), I need:

{Field}: {question}
  1. {value}: {resulting title}, {price} from {source} (Recommended)
  2. {value}: {resulting title}, {price} from {source}
```

## Duplicate

```
A similar job already exists (ID {id}, received {Rcvd}). Create another order anyway?
  1. Do not create (Recommended)
  2. Create another order
```

## Updated row

```
Updated #{id}: {Field} {old} → {new}.
{Repriced: "Size changed, so Cost per is now {price} from {source}."}
{Complete: "#{id} was already {Done}, so billing may need adjusting."}
```

## Dry run

```
Dry run, nothing written.

Row: [[{ID}, "{Job}", "{Client}", "{Size}", {Quantity}, "{Cost per}", "{Done}", "{Paper Type}", "{Promised}", "{Rcvd}"]]
Price source: {price source}
Would ask: {question, or "nothing"}
Would add to Print Prices: {row, or "nothing"}
Duplicate check: {"no match in the last 120 rows", or "matches #{id}"}
```
