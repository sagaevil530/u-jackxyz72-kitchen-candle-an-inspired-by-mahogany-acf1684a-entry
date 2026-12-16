#!/usr/bin/env python3
"""Write the inspired-by mahogany teakwood candle recipe to /output/entry.txt."""
import os

ENTRY = """Mahogany Teakwood, inspired-by: an original blend from public notes only, not the proprietary formula.

Makes one 220 ml jar, 7 cm across. Weigh 200 g soy-coconut wax and 18 g fragrance (9% load; check under each oil's stated max): 7 g rich mahogany, 6 g black teakwood, 3 g dark oak, 2 g frosted lavender. Woods lead; lavender is only the cool lift. Wick: one pre-tabbed CD-10 cotton wick.
1. Stick wick centred on jar base; warm jar so wax does not pull away.
2. Melt wax in a jug in simmering water (double boiler, never direct heat) to 85C/185F.
3. Off heat at 71C/160F add fragrance; stir slowly 2 minutes to bind it without whipping in air.
4. At 57C/135F pour slowly down jar wall, leaving 1 cm headspace; hold wick centred.
5. Cool undisturbed 24 hours, lid, cure 10-14 days; trim wick to 6 mm, first burn till melt pool nears edge.
Safety: burn on a heatproof surface away from drafts/flammables, never unattended or over 4 hours, and stop with 12 mm wax left."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
