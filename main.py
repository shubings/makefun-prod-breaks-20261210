"""Famous Last Words Before Prod Breaks — make.fun entry.

Competition: u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01

Writes the entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output, then the working directory).
"""

from os import environ
from pathlib import Path

# The last words: the tests are green because the failing ones
# were deleted, and prod is about to find out.
ENTRY_PARTS = (
    "Tests are green now — I fixed the three failing ones by",
    "deleting them. Deploying to prod.",
)
ENTRY_TEXT = " ".join(ENTRY_PARTS) + "\n"


def output_dir() -> Path:
    """Resolve where entry.txt should be written."""
    configured = environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry() -> None:
    folder = output_dir()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
