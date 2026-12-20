import os
import re
import sys

# One text message, as typed by a dog who takes home security very seriously.
TEXT = (
    "Emergency: the vacuum is awake, the mailman survived, and I have "
    "bravely hidden your left shoe in the garden so neither of them "
    "can use it against us."
)


def validate(text):
    # Self-check against the gate: one short, non-empty, single-line text.
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    endings = re.findall(r"[.!?](?:\s|$)", text)
    if len(endings) != 1:
        raise ValueError(f"entry must be exactly one sentence, got {len(endings)}")


def main():
    validate(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != TEXT + "\n":
        raise ValueError("readback does not match the entry text")
    validate(written.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
