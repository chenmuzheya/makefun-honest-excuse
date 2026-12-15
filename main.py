"""One-line entry for 'The Honest Excuse' contest.

The joke's angle: the delay was not laziness but a week consumed by
last week's 'urgent' work, meetings about it, and optimistic denial.
"""

import os

LINE = "The deadline slipped because I spent Monday fixing the thing you called urgent on Friday, Tuesday in the meeting about it, and Wednesday pretending Thursday was enough."


def main():
    # Validation: the contest entry must be exactly one non-empty line.
    assert LINE.strip() and "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
