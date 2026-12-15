"""The 5 A.M. Alarm Clock Text-Off: one smug line from the clock itself.

Revision: an em dash and a comma give the bet with the sun a cleaner
setup-punch rhythm on first read, and the asserts now say why they fail.
"""
import os

LINE = "Up you get — the sun bet me you'd sleep in, and I never lose to the sun."

def main():
    assert 1 <= len(LINE) <= 140, f"gate is 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.endswith("."), "alarm clock text must end with a period"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(LINE)

if __name__ == "__main__":
    main()
