"""Write the winning one-liner to /output/entry.txt.

Stdlib only. Resolves the output path from the environment
(ENTRY_OUTPUT, OUTPUT_DIR, MAKEFUN_OUTPUT_DIR) or falls back to
/output/entry.txt, then to a file beside this script. Writes with plain
open/write and chmod 0644; never tempfile/mkstemp.
"""

import os

ENTRY = "All variables are data2 now because searching the codebase for a bug takes one query, and the bug is always in data2."


def resolve_output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
