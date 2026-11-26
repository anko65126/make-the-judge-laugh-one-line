"""Entry program for 'Make the Judge Laugh in One Line'.

One funny line, 200 characters or fewer, on any topic: a tiny story with
a punchline. The smart fridge has caught its owner cheating with the
microwave and sent a breakup letter - domestic appliances, jealousy, and
an inbox no one asked for, all in a single breath.
"""

import sys
from pathlib import Path

LINE = "My smart fridge just emailed me a breakup letter — apparently I've been seeing the microwave behind its back for months, and the toaster knew all along."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
