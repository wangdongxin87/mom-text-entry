"""Mom just learned to text: the one message she would send.

Draft thinking: the comedy is in the format, not just the words.
All caps, full sentences, a formal sign-off, and treating a text
like a letter that needs confirmation of receipt. The best beat is
mom asking for a phone call just to discuss the text itself.
"""

import os

# Final: the P.S. phone call about the text is the punchline.
LINE = (
    "HELLO SON. THIS IS MOM. I AM TEXTING NOW. REPLY SO I KNOW "
    "IT WORKED. P.S. CALL ME SO I CAN TELL YOU I TEXTED. LOVE, MOM"
)

MAX_CHARS = 120


def main() -> None:
    # Collapse whitespace; the shouting caps are intentional, keep them.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
