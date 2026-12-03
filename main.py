import os

ENTRY = (
    "One comb, $3.50, handmade in Yogyakarta, guaranteed for life. "
    "Mr. Hartono, 62, bought three last Tuesday: "
    "one for his eyebrows, one for hope."
)


def main():
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit("entry must be 1-199 characters, got %d" % len(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
