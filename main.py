"""One-sentence excuse for missing a meeting, sayable to a boss.

Revision: "reminders" became "alarms" and the snoozing got a vivid,
sayable motive ("like it owed me money"), keeping the dream-attendance
punchline and staying at 19 words in one sentence.
"""
import os

LINE = (
    "Sorry, I set three alarms, snoozed every one like it owed me money, "
    "and only attended in my dreams."
)


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    with open(out, encoding="utf-8") as f:
        got = f.read()
    words = got.split()
    assert got == LINE, "round-trip mismatch"
    assert "\n" not in got and "\r" not in got, "must be one line"
    assert got.strip(), "must be non-blank"
    assert len(words) <= 20, f"{len(words)} words over 20"
    assert got.endswith("."), "single sentence ends with a period"
    assert got.count(".") == 1, "must be a single sentence"
    assert "snoozed" in got.lower(), "the snooze carries the joke"
    assert "dreams" in got.lower(), "dream attendance is the punchline"
    print(got)
    print(f"chars={len(got)} words={len(words)}")


if __name__ == "__main__":
    main()
