"""Write Grandpa's funniest one-liner to /output/entry.txt.

The comedy is in the escalation: three small domestic confusions,
then the reveal that the family update reached the plumber first,
and his cheerful reply as the punchline. The sign-off keeps it
sounding like a real grandfather's text rather than a stand-up joke.
"""

import os

# One single line, well inside the 200-character gate.
LINE = (
    "Tell your mother I found my glasses on my head, put the TV "
    "remote in the fridge, and sent this to the plumber first by "
    "mistake. He says hi, and the sink can wait. Love, Grandpa"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 200


def validate(text):
    """Return text if it passes the gate, otherwise raise ValueError."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds 200 characters")
    text.encode("utf-8")
    return text


def write_entry(path=OUTPUT_PATH):
    """Validate the line and write it, creating the folder if needed."""
    text = validate(LINE)
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return text


def main():
    write_entry()


if __name__ == "__main__":
    main()
