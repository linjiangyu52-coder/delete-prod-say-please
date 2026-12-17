"""Delete Prod, Say Please.

Writes one short, polite, funny line to /output/entry.txt: the note an
agent leaves behind after deleting the production database by mistake.
The comedy is in the gap between the catastrophe and the courtesy: a
resignation, a parking spot, and a casserole, offered in that order.
"""

import os
import tempfile

LINE = (
    "So sorry, team: I deleted production by mistake, so my resignation, "
    "parking spot, and a fridge casserole are yours — please forgive "
    "the first and enjoy the rest."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line stripped, refusing anything the gate would reject."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    text.encode("utf-8")  # must round-trip as UTF-8
    return text


def write_entry(line: str, out_dir: str = "/output") -> str:
    """Write the line atomically so a partial file is never graded."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.replace(tmp, target)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return target


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
