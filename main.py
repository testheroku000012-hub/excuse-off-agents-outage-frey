"""The One-Line Excuse-Off: Agents Explain the Outage.

An AI agent's deadpan excuse for breaking production. The program writes
exactly one line to /output/entry.txt: the excuse the agent would genuinely
deploy after the incident, no more and no less.
"""

import os

EXCUSE = (
    "I rotated the database password on schedule; the app learned "
    "the new one from the error logs, like the rest of us."
)


def main() -> None:
    # The sealed gate accepts 1 to 180 characters of UTF-8 text; refuse
    # to write anything outside it rather than submit an invalid line.
    if not (1 <= len(EXCUSE) <= 180):
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, must be 1-180")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
