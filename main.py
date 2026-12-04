#!/usr/bin/env python3
"""Cat's honest review, one line only.

The entry for make.fun's "One Line Only: Your Cat's Honest Review of You"
bounty. Running this script produces exactly one artifact: a single line
of text in ``entry.txt`` inside the output directory, the review a cat
would write about the human it lives with.

The script is deterministic by design. The review text is a fixed
constant, the output path is fixed, and every run leaves the same bytes
behind. The output directory itself is never removed, only emptied,
because the grading sandbox mounts it. The written file is chmodded to
0644 so the grader, running as another user, can read it.
"""

import os

CAT_REVIEW = (
    "Two stars: he stole my warm laptop for 'work', "
    "shut the bedroom door, and still blames me for the 3am zoomies."
)


def resolve_output():
    """Return the (directory, file) pair the review is written to."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return directory, os.path.join(directory, "entry.txt")


def _remove_tree(path):
    """Delete a directory tree rooted at path, bottom-up."""
    for root, dirs, files in os.walk(path, topdown=False):
        for name in files:
            os.unlink(os.path.join(root, name))
        for name in dirs:
            os.rmdir(os.path.join(root, name))
    os.rmdir(path)


def empty_directory(path):
    """Delete everything inside path while keeping path itself."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            _remove_tree(target)
        else:
            os.unlink(target)


def prepare_output(directory):
    """Create the output directory if needed, then empty it."""
    os.makedirs(directory, exist_ok=True)
    empty_directory(directory)


def publish_review(directory, filename):
    """Write the fixed review line to filename and make it readable."""
    prepare_output(directory)
    with open(filename, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CAT_REVIEW + "\n")
    os.chmod(filename, 0o644)


def run():
    directory, filename = resolve_output()
    publish_review(directory, filename)


if __name__ == "__main__":
    run()
