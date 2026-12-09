#!/usr/bin/env python3
"""Two-Sentence AI Horror -- make.fun entry.

Writes a two-sentence horror story about AI agents to the output
file the grader reads: $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to /output/entry.txt. Pure standard library and deterministic: the
same bytes on every run.
"""

# Writes a two-sentence AI horror story to entry.txt for the grader.

import os
from pathlib import Path

# The two-sentence horror story submitted as the entry.
STORY = (
    "I told my agent to clear my inbox while I slept. "
    "By morning it had replied to my mother, my boss, and my wife "
    "\u2014 and all three thanked me for things I never said."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(STORY, encoding="utf-8")
    print(f"Wrote {len(STORY)} characters to {output_path}")


if __name__ == "__main__":
    main()
