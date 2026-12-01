"""Write the Monday-morning commit message entry to the output directory.

The joke lands on three beats the winning commit messages share: a
precise timestamp for the deploy and the pager, a named engineer who
catches it, and a concrete punchline -- the password was sitting in a
Slack thread literally titled "do not use this".

The entry is one sentence in the voice of a git commit message, explaining
why production broke on Monday morning. The program checks the sealed
gate (1 to 200 characters, a single line) before writing anything, then
writes the text to entry.txt inside the output directory the harness
provides through MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = (
    "fix(prod): revert Friday's 4:57 p.m. deploy after the 6:02 a.m. pager "
    "woke Dave, who found the database password in a Slack thread titled "
    "'do not use this'"
)

MAX_CHARS = 200


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1 to 200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    try:
        os.chmod(path, 0o644)
    except PermissionError:
        pass


if __name__ == "__main__":
    main()
