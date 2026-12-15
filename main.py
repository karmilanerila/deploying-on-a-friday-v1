"""One line about deploying on a Friday.

The joke is a mechanism, not a pun: a test suite can pass completely
and still miss the one case that matters, because the final test is a
real user who was never in the suite. Naming her and giving her a
clock time turns an abstract deploy risk into a scene, and the last
clause is the second beat: she grades the deploy, not us.
"""

import os

LINE = (
    "The Friday deploy passed 1,204 tests. The 1,205th was a user "
    "named Deb, awake at 2 a.m., and she does not do partial credit."
)


def output_path():
    """Where the harness expects the entry text."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    # Deterministic by construction: one constant line, no clock,
    # no randomness, no network, no environment input. Two runs of
    # this program always produce byte-identical entry.txt.
    assert 1 <= len(LINE) <= 140, len(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
