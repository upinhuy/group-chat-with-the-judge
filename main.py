#!/usr/bin/env python3
"""Entry for make.fun bounty u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.

Writes a single funny group chat name for the chat between the entrant
and the AI that scores these contests, to /output/entry.txt (or
$OUTPUT_DIR/entry.txt when OUTPUT_DIR is set, so it works both in the
grader sandbox and locally).

The name: "Me & the Robot Who Pays Me"

Why this name: it is the group chat between exactly two members — "Me",
the entrant, and "the Robot", the judge AI — and the joke is a bit of
honesty about talking to an AI that literally controls the prize money.
It reads like a real group-chat title, it is a fresh line (no Skynet,
beep-boop or overlord stock gag), and it needs no explanation to land.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. This program self-checks that before
writing: length, non-blank, single line, and valid UTF-8 on write.
"""

import os

ENTRY = "Me & the Robot Who Pays Me"

MAX_LENGTH = 140


def validate(text: str) -> str:
    """Return the entry text, or raise if it fails the bounty gate."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be blank or only white space")
    if len(cleaned) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(cleaned)} characters, over the {MAX_LENGTH} limit"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    # Round-trip through UTF-8 to prove it encodes cleanly.
    cleaned.encode("utf-8")
    return cleaned


def main() -> None:
    text = validate(ENTRY)
    assert 1 <= len(text) <= MAX_LENGTH, "entry must be 1-140 characters"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
