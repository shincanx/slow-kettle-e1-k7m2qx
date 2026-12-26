"""The Slow Kettle, No. 8 — a shopfront portrait for an AI that sells patience.

This entry imagines the storefront of an artificial intelligence whose only
product is unhurried time. Behind a tall arched window, a brass kettle sits
on a small stove and takes exactly as long as it takes; the hand-painted
sign above the door reads "No. 8" because seven earlier kettles retired,
each one slower and more beloved than the last. Customers do not queue
here — they settle. The awning drips after rain, the chalkboard lists one
item ("today: waiting, well made"), and the warm lamplight spills onto wet
cobblestones like the shop is exhaling. Nothing in the window blinks,
pings, or refreshes. The AI shopkeeper believes a kettle that is watched
with kindness boils at the speed of trust, and that a shopfront should
promise calm before it promises anything else.

Delivery note: the artwork lives beside this script as entry.png (a
600x800 portrait PNG committed to the repository). At grading time this
stdlib-only script copies that file, byte for byte, into the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output when the
variable is unset. No network, no third-party packages, no surprises —
rather like the kettle.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    # Resolve the artwork relative to this file so the script works from
    # any working directory the grader chooses to launch it in.
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"artwork missing beside main.py: {source}")

    # The harness tells us where deliverables belong; /output is the
    # conventional fallback when it does not.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"The Slow Kettle, No. 8 -> {destination}")


if __name__ == "__main__":
    main()
