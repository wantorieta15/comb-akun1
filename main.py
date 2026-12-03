import os

ENTRY = (
    "This comb is $4.99, teak, 27 teeth, never once snagged. "
    "Your scalp is the smoothest runway it will ever meet. "
    "Buy it before your reflection does."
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
