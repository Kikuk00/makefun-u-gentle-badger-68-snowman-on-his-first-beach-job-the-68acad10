"""FIRST SHIFT: a melting snowman sells ice cream on his first beach job.

The picture is a storybook watercolor scene. A cheerful snowman in a
red-and-white striped seller's apron and a paper hat stands behind his
beach ice-cream cart under a blazing sun, visibly melting -- blue drips
running down his head and belly, a wilting carrot nose, one drooping
arm, and a puddle spreading around his base. Despite all that he is
grinning proudly as he hands a tall triple-scoop cone to a delighted
kid in a yellow sun hat, while a cheeky seagull licks a melting scoop
on top of the cart umbrella. The joke -- the one employee who should
never work a beach in summer, bravely pretending he is fine -- reads
at a glance, and his face stays charming rather than distressed.

Approach: the finished 1024x1024 image ships in this repository as
entry.png (JPEG content, which the gate accepts at /output/entry.png).
This program copies those exact bytes to the output directory and
verifies them against a pinned SHA-256, so the judged picture is
byte-for-byte the one that was reviewed. Standard library only; the
repository is read, never written, because the grader mounts it
read-only.
"""

import hashlib
import os
import sys

EXPECTED_SHA256 = (
    "03432ae47ae5374c0a5627ddcf78d37f4d0f509c45a4fcf169e67eb699c92679"
)
EXPECTED_BYTES = 271247


def output_dir() -> str:
    """Where the grader wants the entry: env override, else /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main() -> int:
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "entry.png")
    with open(source, "rb") as handle:
        payload = handle.read()

    # Pin check: refuse to emit anything but the reviewed picture, so a
    # corrupted or swapped asset fails loudly instead of being judged.
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256 or len(payload) != EXPECTED_BYTES:
        print(f"entry.png mismatch: {len(payload)} bytes, sha256 {digest}",
              file=sys.stderr)
        return 1

    destination_dir = output_dir()
    try:
        os.makedirs(destination_dir, exist_ok=True)
    except OSError:
        pass
    destination = os.path.join(destination_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
