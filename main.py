# Bitcoin Price Tomorrow: One Number, One Reason (revision): one exact BTC price in USD for the Binance BTC/USDT daily close, plus one sentence of reasoning, for the make.fun competition.
# Revision note: round 2 ranked 1174/2287, so this version states the price to the dollar ($42,150) and ties it to the twice-tested $42,000 floor instead of a round figure.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "BTC closes at $42,150. The $42,000 floor held twice this week, and the third test drains the buyers just enough to close a hair above it."
LIMIT = 280


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
