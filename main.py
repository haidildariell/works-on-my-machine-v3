"""One-line excuse entry: It Works on My Machine."""

import os

ENTRY = (
    "It works on my machine because the fix lived only in "
    "final_v7_REAL.py, never committed — at 14:47 Marta, our biggest "
    "client, watched production reheat the bug I'd 'fixed' 19 days earlier."
)


def _write(path, text):
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return True
    except OSError:
        return False


def write_entry():
    text = ENTRY + "\n"
    _write("/output/entry.txt", text)
    _write("entry.txt", text)
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
