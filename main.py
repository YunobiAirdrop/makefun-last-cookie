"""Last Cookie Excuse: writes one deterministic excuse line (<=120 chars)."""
import os

LINE = "Sorry, Mum — it wobbled at 11:47, so I ate it, left a coaster decoy, and Dad has bitten it twice. Still chewing."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
