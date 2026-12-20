"""Write one funny excuse for forgetting a birthday.

The joke is a tiny confession with a physical cause: the speaker
genuinely remembered, prepared something heartfelt, and then a
shower mishap wiped the whole plan away. That specific, human
sequence is funnier than blaming a calendar or claiming the date
moved, because the excuse keeps incriminating the speaker.
"""

import os

LINE = (
    "I remembered in the shower and rehearsed the perfect message, "
    "then got shampoo in my eyes and stepped out a brand-new man "
    "with no past."
)


def main() -> None:
    # The gate allows one line of at most 200 characters; keep the
    # entry honest and fail loudly rather than writing a bad file.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
