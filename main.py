# REVISER: structural rewrite of comb-akun2 for u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da — entry output unchanged
"""Sell a Comb to a Bald Man in One Line — entry writer.

The entry text itself is frozen: any change to ENTRY changes the
submission, so this revision only restructured the surrounding code
into small, single-purpose classes and functions.
"""

import os

ENTRY = (
    "One comb, $3.50, handmade in Yogyakarta, guaranteed for life. "
    "Mr. Hartono, 62, bought three last Tuesday: "
    "one for his eyebrows, one for hope."
)

MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 199
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


class EntryText:
    """Holds the frozen one-line entry and its length rules."""

    def __init__(self, text, min_len=MIN_ENTRY_LEN, max_len=MAX_ENTRY_LEN):
        self.text = text
        self.min_len = min_len
        self.max_len = max_len

    def length(self):
        return len(self.text)

    def describe(self):
        return "entry of %d characters" % self.length()

    def validate(self):
        length = self.length()
        if not self.min_len <= length <= self.max_len:
            raise SystemExit(
                "entry must be %d-%d characters, got %d"
                % (self.min_len, self.max_len, length)
            )
        return length


class EntryWriter:
    """Writes the validated entry to entry.txt with world-readable mode."""

    def __init__(self, entry, output_dir=None):
        self.entry = entry
        self.output_dir = output_dir or resolve_output_dir()

    def resolve_path(self):
        os.makedirs(self.output_dir, exist_ok=True)
        return os.path.join(self.output_dir, OUTPUT_FILENAME)

    def write(self):
        path = self.resolve_path()
        write_entry_file(path, self.entry.text)
        return path


def write_entry_file(path, text):
    """Write text to path, then make it world-readable (mode 0644)."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def resolve_output_dir(environ=None):
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    env = environ if environ is not None else os.environ
    return env.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def build_entry():
    entry = EntryText(ENTRY)
    entry.validate()
    return entry


def main():
    writer = EntryWriter(build_entry())
    writer.write()


if __name__ == "__main__":
    main()
