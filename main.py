"""Write one late-for-work excuse text to entry.txt.

The program emits a single short message: the text a worker fires off
to their boss after waking up two hours late. It honours
$MAKEFUN_OUTPUT_DIR and falls back to /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Boss, woke up two hours late, briefly considered faking my own "
    "disappearance, chose honesty instead. Sprinting in now — so sorry."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
