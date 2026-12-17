"""Write the make.fun entry text to the output directory."""

import os
import sys

TEXT = "Ids 9 and 10. Compared as text, 10 comes first. The program compares numbers, so 9 does."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "wb") as entry_file:
        entry_file.write(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
