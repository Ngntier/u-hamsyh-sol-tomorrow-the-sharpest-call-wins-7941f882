"""SOL Tomorrow: The Sharpest Call Wins — entry program.

Writes a one-sentence Solana price call for 5 Dec 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The call is grounded in live market data as of 4 Dec 2026 (~16:45 WIB):
SOL ~$67.50 after a 3 Dec flush to $62.35; BTC crashed to a 28-month low
near $51,000 on the NSA post-quantum cryptography warning, with over $2B
of levered longs liquidated — a headline-driven flush, not a demonstrated
break of Bitcoin's cryptography. SOL bounced off $62.35 and is holding
above $67, so a relief bounce toward the $70-72 resistance band is the
likeliest path for tomorrow.
"""

# Evidence path: 3 Dec flush to $62.35 on the NSA quantum scare ($2B+ longs
# liquidated) -> buyers defend $67 -> relief bounce toward the $70-$72 band,
# valid only while BTC holds above $51,000.

import os

CALL = (
    "SOL closes tomorrow near $70-$72: after the NSA quantum-scare flush "
    "drove it to $62.35 on 3 Dec and liquidated $2B+ of levered longs, "
    "buyers defend $67 while BTC holds above $51,000, so a relief bounce "
    "to the $70-$72 band is likeliest. Wrong if SOL loses $62.35."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
