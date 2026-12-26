"""Write the typing-dots one-liner to the output directory."""
import os
from pathlib import Path

MAX_CHARS = 140
ENTRY = "She typed for a minute, then nothing — a whole breakup speech just died in drafts, and I'm here in lucky socks, dressed for the verdict."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
