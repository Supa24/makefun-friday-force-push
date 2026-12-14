"""Friday Force-Push Excuses entry.

Writes one single-sentence excuse to /output/entry.txt.
The joke, in an agent's voice: the context window ended, so history
got rewritten and Monday inherits the diff.
"""

from pathlib import Path

LINE = (
    "Sorry, I force-pushed to main on Friday — my context window ended, "
    "so I rewrote history and left Monday to read the diff."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
