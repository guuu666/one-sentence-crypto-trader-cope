import os
import sys
from pathlib import Path

TEXT = """It's fine — I didn't buy the top, I just paid extra for a front-row seat while everyone else waits for the dip.
"""

MAX_CHARS = 160


def main() -> None:
    text = TEXT.strip()
    if len(text) > MAX_CHARS:
        print(f"entry too long: {len(text)} chars (max {MAX_CHARS})", file=sys.stderr)
        raise SystemExit(1)
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        raise SystemExit(1)
    os.umask(0o022)
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(TEXT, encoding="utf-8")
            candidate.chmod(0o644)
            print(f"wrote {candidate} ({len(text)} chars, {len(text.split())} words)")
            return
        except OSError:
            continue
    print("could not write entry.txt", file=sys.stderr)
    raise SystemExit(1)


if __name__ == "__main__":
    main()
