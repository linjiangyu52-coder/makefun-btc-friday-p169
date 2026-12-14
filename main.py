"""Bitcoin Next Friday: one number, one reason.

The call: the spot-ETF "comeback" week was a single fund. FBTC took in
about $606M while the twelve U.S. spot Bitcoin ETFs netted $571M, and
the flow already reversed on Thursday-Friday (about -$238M combined).
With Bitcoin near $47.7k after snapping a nine-week losing streak and
$50k overhead, a bounce carried by one buyer and already leaking has
no second bid to hold it into Friday, Dec 18.

Writes the single-line call to /output/entry.txt (the make.fun text
harness artifact), falling back to ./entry.txt for local runs.
"""

import os

PRICE_USD = 46_420
LINE = (
    f"BTC ${PRICE_USD:,} next Friday: the $571M ETF inflow week was one "
    "fund (FBTC +$606M) and reversed -$238M Thu-Fri, so the bounce "
    "has no second buyer under $50k."
)


def validate(line: str) -> str:
    """Gate rules: UTF-8 text, 1-160 characters, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} chars, limit is 160")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{len(line)} chars -> {path}")
    print(line)


if __name__ == "__main__":
    main()
