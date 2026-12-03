"""One-Line Office Joke Laugh-Off entry (variant 2).

Writes a single original one-line joke about office life to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
Pure stdlib, deterministic, no network.

The joke: one concrete incident, deadpan voice, addressed at "you".
You carve out focus time on your calendar, and your manager books
straight over it with a meeting whose very title eats the focus time
it claims to discuss. The meeting title is the landing line; nothing
after it explains the punchline.
"""

import os

JOKE = (
    "You blocked your calendar as 'focus time', and your manager booked "
    "over it with a meeting titled 'quick sync about focus time'."
)


def main() -> None:
    # Enforce the kit gate inside the program itself: the sealed scorer
    # only accepts UTF-8 text of 1 to 200 characters, not only whitespace.
    # Fail loudly instead of silently writing an entry that cannot be judged.
    if not JOKE.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(JOKE) > 200:
        raise SystemExit(f"entry is {len(JOKE)} characters, over the 200 limit")
    if "\n" in JOKE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
