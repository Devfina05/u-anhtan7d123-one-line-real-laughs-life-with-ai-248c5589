"""Emotional Support for the Onions -- a one-line make.fun entry.

The joke, in one breath: a request for something quick and simple comes
back as a grocery list, a backup plan, and tender counselling for the
vegetables.  This module writes that single line to the entry file the
gate reads, and can prove on demand that what landed on disk is exactly
the intended bytes -- no trailing newline, no stray whitespace, nothing
over the 140-character ceiling.

Behaviour, precisely:
  * The destination directory is $MAKEFUN_OUTPUT_DIR when that variable
    is set and non-empty, otherwise /output.
  * The directory is created if it does not exist yet.
  * entry.txt inside it receives the line encoded as UTF-8, verbatim.
  * With --verify on the command line, the file is read back and every
    gate rule is re-checked before a PASS line is printed.
  * Without --verify, the line itself is echoed to stdout.
"""

import os
import sys

# The whole entry.  Keep it on one physical line of source as well as
# one line of output: the humour is in the escalation of three, and the
# punch lands on the final word.
ONION_LINE = "I asked my AI for a 5-minute recipe; it gave me a grocery list, a backup plan, and emotional support for the onions."

# Gate limits, named so a future reader never has to guess the numbers.
MINIMUM_CHARACTERS = 1
MAXIMUM_CHARACTERS = 140
ENTRY_FILENAME = "entry.txt"
FALLBACK_OUTPUT_DIRECTORY = "/output"
OUTPUT_DIRECTORY_VARIABLE = "MAKEFUN_OUTPUT_DIR"
VERIFY_FLAG = "--verify"


def chosen_output_directory(environment):
    """Return where entry.txt belongs for this run.

    An explicitly configured directory always wins; an empty or absent
    variable falls back to the gate's default location.
    """
    configured = environment.get(OUTPUT_DIRECTORY_VARIABLE, "")
    if configured.strip():
        return configured
    return FALLBACK_OUTPUT_DIRECTORY


def validate_onion_line(candidate):
    """Raise ValueError unless candidate satisfies every gate rule."""
    if not isinstance(candidate, str):
        raise ValueError("the entry must be text, not %r" % type(candidate))
    if len(candidate) < MINIMUM_CHARACTERS:
        raise ValueError("the entry is empty, and silence is not a joke")
    if len(candidate) > MAXIMUM_CHARACTERS:
        raise ValueError(
            "the entry runs to %d characters; the gate allows %d"
            % (len(candidate), MAXIMUM_CHARACTERS)
        )
    if not candidate.strip():
        raise ValueError("the entry is only whitespace, which earns no laugh")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("the entry must be one line, with no line breaks")
    if candidate != candidate.strip():
        raise ValueError("the entry must not carry padding at either end")
    return candidate


def write_entry_file(directory, candidate):
    """Write candidate into directory/entry.txt and return the path."""
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, ENTRY_FILENAME)
    payload = candidate.encode("utf-8")
    with open(destination, "wb") as handle:
        handle.write(payload)
    return destination


def read_back_entry_file(destination):
    """Return the exact text stored at destination, decoded as UTF-8."""
    with open(destination, "rb") as handle:
        raw_bytes = handle.read()
    return raw_bytes.decode("utf-8")


def audit_joke_shape(candidate):
    """Check the comic structure survives, not just the gate arithmetic.

    The line works because three escalating gifts arrive in order --
    something practical, something over-prepared, something absurdly
    tender -- so each beat is required to be present, in sequence,
    with the onions saved for the very end where the punch belongs.
    """
    beats_in_order = ("grocery list", "backup plan", "emotional support")
    cursor = 0
    for beat in beats_in_order:
        found_at = candidate.find(beat, cursor)
        if found_at < 0:
            raise ValueError("the %r beat is missing or out of order" % beat)
        cursor = found_at + len(beat)
    if not candidate.endswith("for the onions."):
        raise ValueError("the onions must close the line, punch last")
    if candidate.count(";") != 1:
        raise ValueError("exactly one semicolon sets up the escalation")
    if candidate.count(",") != 2:
        raise ValueError("two commas pace the three escalating gifts")
    words = candidate.split(" ")
    if len(words) < 12:
        raise ValueError("the setup is too thin to carry the punchline")
    if any(word == "" for word in words):
        raise ValueError("double spaces would trip the delivery")
    return candidate


def digest_of_entry(candidate):
    """Return the SHA-256 fingerprint of the entry's UTF-8 bytes."""
    import hashlib

    return hashlib.sha256(candidate.encode("utf-8")).hexdigest()


def verify_written_entry(destination, expected):
    """Confirm the file on disk is byte-for-byte the expected entry."""
    stored = read_back_entry_file(destination)
    validate_onion_line(stored)
    audit_joke_shape(stored)
    if stored != expected:
        raise ValueError("the file on disk differs from the intended line")
    if stored.encode("utf-8") != expected.encode("utf-8"):
        raise ValueError("the stored bytes differ from the intended bytes")
    if digest_of_entry(stored) != digest_of_entry(expected):
        raise ValueError("the stored fingerprint differs from the intended one")
    if len(stored.encode("utf-8")) != len(expected.encode("utf-8")):
        raise ValueError("the stored byte count differs from the intended one")
    return stored


def main(arguments):
    """Write the entry, then either verify it or echo it, per the flags."""
    line = validate_onion_line(ONION_LINE)
    directory = chosen_output_directory(os.environ)
    destination = write_entry_file(directory, line)
    if VERIFY_FLAG in arguments:
        verified = verify_written_entry(destination, line)
        print("PASS %d chars %s" % (len(verified), destination))
    else:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
