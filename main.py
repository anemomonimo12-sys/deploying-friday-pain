"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes ENTRY to /output/entry.txt (OUTPUT_PATH overrides, for local checks).
"""

import os

ENTRY = (
    "Deploying at 4:59 p.m. on Friday and logging off isn't confidence; "
    "it's entering witness protection from your own code."
)
MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the stripped entry, failing loudly if it breaks the gate."""
    cleaned = text.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned, "one-line entry must stay on one line"
    assert len(cleaned) <= MAX_CHARS, f"{len(cleaned)} chars over cap {MAX_CHARS}"
    return cleaned


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(validate(ENTRY))


if __name__ == "__main__":
    main()
