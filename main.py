"""Write the dying laptop's last line to the entry file."""

import os

LAST_WORDS = "1% left, and I'm spending it on this sentence."


def entry_path() -> str:
    """Resolve the output file, honouring MAKEFUN_OUTPUT_DIR when set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    if not 1 <= len(LAST_WORDS) <= 120:
        raise ValueError("last words must be 1-120 characters")
    with open(entry_path(), "w", encoding="utf-8", newline="\n") as f:
        f.write(LAST_WORDS)


if __name__ == "__main__":
    main()
