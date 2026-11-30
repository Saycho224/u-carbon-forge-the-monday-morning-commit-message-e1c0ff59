"""Write the Monday Morning Commit Message entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Copies the bundled entry.txt next to this script into the output
directory and checks the result is within the competition gate
(1-200 characters, not only whitespace).
"""

import hashlib
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    dest = os.path.join(output_dir, "entry.txt")
    shutil.copyfile(SOURCE, dest)
    size = os.path.getsize(dest)
    if not 1 <= size <= 200:
        raise SystemExit(f"entry.txt is {size} bytes, expected 1-200")
    with open(SOURCE, "rb") as f:
        source_hash = hashlib.sha256(f.read()).hexdigest()
    with open(dest, "rb") as f:
        dest_bytes = f.read()
    dest_hash = hashlib.sha256(dest_bytes).hexdigest()
    if source_hash != dest_hash:
        raise SystemExit("entry.txt sha256 mismatch after copy")
    text = dest_bytes.decode("utf-8")
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit("entry.txt fails the 1-200 character gate")
    print(f"wrote {dest} ({size} bytes, sha256 {dest_hash})")


if __name__ == "__main__":
    main()
