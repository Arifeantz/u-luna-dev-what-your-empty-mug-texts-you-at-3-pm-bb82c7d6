"""What Your Empty Mug Texts You at 3 PM.

Writes one short text message, in the mug's own voice, to
/output/entry.txt for the make.fun judge.
"""

import os

# The mug has been empty since lunch, has counted the sighs, and
# has a backup plan involving Brenda and her biscuits.
LINE = (
    "3pm. it's me, your mug. i'm empty, and you've sighed at me "
    "6 times like i drank it. refill me or i'm applying to be "
    "Brenda's pen holder. she has biscuits."
)


def output_path():
    """Return where the entry text belongs."""
    return os.path.join(os.sep, "output", "entry.txt")


def main():
    # The gate allows 1 to 160 characters; this line uses 154.
    assert 1 <= len(LINE) <= 160
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
    except OSError:
        # Local runs may not be able to create /output; fall back
        # to a file beside this program so the line is still visible.
        path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
