<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/berry-glyph-dark.svg">
    <img src="docs/images/berry-glyph-light.svg" alt="" width="40" height="40">
  </picture>
</p>

# skills-library

Claude skills by [Michael Berry](https://mberry.me), written for real operations work. A skill is a folder of instructions and reference files that Claude loads to do one job the same way every time. Each skill here lives in `skills/<name>/`, with its `SKILL.md` plus the config, schemas, templates, worked examples and tests it needs.

| Skill | What it does |
|---|---|
| [print-recorder](#print-recorder) | Records print orders in a print shop's Google Sheet job tracker: matches the client, looks up specs and price in the sheet, works out the deadline, and asks only when something is missing. |

---

## print-recorder

[`skills/print-recorder/`](skills/print-recorder/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/print-recorder-hero-dark.png">
  <img src="docs/images/print-recorder-hero-light.png" alt="A pasted client email asking for 60 and 40 table tents becomes one Job Log row: number 713, 100 table tents for Saltwater Grill, $0.35 each, due Monday 4:00 PM." width="100%">
</picture>

### The problem

A print counter takes orders in every shape: "300 menus for Friday", a forwarded email with two line items, a text that says "same as last time". Someone then types each one into a job tracker. Typing errors there turn into billing errors later: a wrong price, a duplicate job, a deadline set to midnight, a client spelled two ways.

print-recorder does that entry. It turns the request into one checked row in the shop's Google Sheet, and it never writes a guess. When a value can't be found in the request or the sheet, it asks, in one question.

I wrote it for the counter at a working print shop. This public version has no shop data in it: every client, job and price in the folder is fictional, and the settings file ships unconfigured.

### What it does

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/print-recorder-job-log-dark.png">
  <img src="docs/images/print-recorder-job-log-light.png" alt="Job Log tab showing jobs 709 to 713. The new row, 713, is highlighted with three notes: quantity combined from two line items, price taken from the catalog, deadline set to 4:00 PM." width="100%">
</picture>

- **Labels every field by where its value came from.** Each field is Explicit (the user said it), Defaulted (a documented default, a catalog price, or a past-job price that agrees), Probable (a good guess that needs a yes), or Missing. Only Probable and Missing fields reach the user, together in one question.
- **Prices from the shop's own records.** It checks the Print Prices catalog first, then past jobs for the same client, size and paper. It never borrows a price from another client, and it ignores catalog entries that aren't a per-piece price, like "same as menus cost".
- **Saves settled prices.** When a price comes from history or from the user's answer, it adds a catalog row, so the next order matches directly.
- **Guards the log.** It takes the next ID from the live sheet, checks the last 120 rows for duplicates, re-reads every write, and never writes a partial row.
- **Reads dates the way front-counter staff do.** "Friday" means the next Friday, a date-only deadline means 4:00 PM, and an unknown time is never written as midnight.
- **Combines line items.** "60 for the patio and 40 for the bar" becomes one row of 100, with the breakdown in the reply.
- **Edits safely.** "Fix the quantity on #711" changes that one cell, and notes when the job was already finished.
- **Dry runs.** Say "dry run" and it does every read and check, then shows the row it would have written and writes nothing.

### First run: welcome and setup

The skill ships unconfigured. The first time someone uses it, it doesn't log anything. It shows a short welcome that says what it does and what you need (a sheet with three tabs and the Google Sheets connector), then offers three options:

1. **Set it up with my sheet**, about 5 minutes (recommended).
2. **Show me a demo first.** It replays a pasted-email order on the fictional sample shop, without touching any real sheet.
3. **Give me the sheet template**, with the three header-only tabs and import steps.

Setup then:

1. Asks for the Google Sheet link and reads the spreadsheet ID from it.
2. Finds the three tabs and asks you to confirm the mapping.
3. Checks the Job Log and Print Prices headers against the expected layout and stops if they differ; the Client List only needs a Name column.
4. Reads your data and drafts settings: job statuses, which statuses mean finished, group tags, billing add-ons.
5. Asks everything else in one message: client abbreviations, time zone, default deadline time, duplicate window.
6. Builds `config.json` and checks it against the schema.
7. Saves it. Claude Code writes the file itself. In the Claude apps, you replace the file in the skill folder and upload the folder again.
8. Suggests a dry run on one of your real clients.

If you arrived with an order, it runs that order as the first dry run. To change a setting later, ask: "add SWG as shorthand for Saltwater Grill", or "promise jobs for 5:00 PM now".

### More detail

The [skill's README](skills/print-recorder/README.md) covers how an order flows step by step, the sheet layout, every setting, the JSON Schemas, the templates, six worked examples and the evals.

### Install

You need Claude with the Google Sheets connector.

- **Claude Code:** copy `skills/print-recorder/` into `~/.claude/skills/`.
- **Claude apps:** zip the `print-recorder` folder and upload it in Claude's settings under Skills.

Then say `set up print-recorder`, or give it an order.

---

## License

Apache 2.0. See [LICENSE](LICENSE).
