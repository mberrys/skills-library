# README images

PNG images for the print-recorder write-up, each in a light and a dark version. They show the fictional sample shop from `skills/print-recorder/templates/sheet/sample/`, in the Michael Berry brand (berry blue, Bricolage Grotesque and DM Sans).

To rebuild after a change: edit `src/build.py`, then run `python3 src/build.py` (with Node Playwright installed). It writes HTML sources to `src/` and screenshots them at 2x with Node Playwright (`src/shoot.js`).

Brand source: [mberrys/27-brand-assets](https://github.com/mberrys/27-brand-assets) (`design/tokens.css`, the hybrid berry glyph in `design/illustrations/berry-glyph-hybrid.svg`, and `visual-identity.md` for the hand-drawn mark rules). `berry-glyph-light.svg` and `berry-glyph-dark.svg` here are that glyph filled with the light and dark accent colors.
