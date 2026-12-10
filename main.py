"""The One-Sentence Dev Horror Story: writes the entry to /output/entry.txt."""

import os

# One sentence, 174 characters: the staging terminal was production all along.
STORY = (
    "At 3:47 AM I finally reproduced the production-only bug in staging, "
    "cheered, and then noticed the hostname: prod-db-01, where my test "
    "DELETE had just emptied the users table."
)


def main() -> None:
    assert 1 <= len(STORY) <= 200
    assert STORY.endswith(".") and STORY.count(".") == 1
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(STORY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
