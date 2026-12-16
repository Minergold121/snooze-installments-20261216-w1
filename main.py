"""One line: the funniest excuse for hitting snooze.

Candidates drafted: a dream performance review (too pleased with
itself), couples therapy with the alarm (cute, familiar), and rising
in installments. The installments line wins: three real alarm times
make it human, and the money metaphor lands the excuse without
explaining it.
"""

from pathlib import Path

LINE = (
    "I got up at 6:00, 6:09, and 6:18 — I'm simply rising in "
    "installments, like everything else I can't afford outright."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1 to 120 characters.
    assert LINE.strip() == LINE and LINE
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    # The joke needs all three wake-ups and the installments turn.
    assert LINE.count(":") == 3  # 6:00, 6:09, 6:18 — three risings
    assert "installments" in LINE and LINE.endswith("outright.")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"[{len(LINE)} chars]")


if __name__ == "__main__":
    main()
