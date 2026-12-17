"""Entry for the make.fun bounty "One Line: The Funniest Excuse for Being Late to Work".

Writes one line -- the excuse -- to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "Sorry I'm late; my alarm clock unionized overnight "
    "and negotiated itself a later start."
)


def main() -> None:
    # The gate reads one UTF-8 line; keep it exact and safely under the cap.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
