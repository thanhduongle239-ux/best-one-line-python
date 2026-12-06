#!/usr/bin/env python3
"""Best One Line of Python — make.fun one-liner entry.

Writes the tournament-winning line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), after verifying the line really is what it
claims to be: a quine that prints its own source, byte for byte.

The line won a 5-candidate pairwise tournament judged on the bounty brief's
own criteria (surprise, usefulness/cleverness, runs as written, tightness):
it beats a prime sieve (a known snippet), a one-line HTTP server (a stdlib
call, no surprise) and a hash demo (runs, but a demo, not a surprise) on
surprise and tightness — the quine's trick is entirely self-contained.
"""

import os
import subprocess
import sys

ENTRY = "s='s=%r;print(s%%s)';print(s%s)"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        sys.argv[1] if len(sys.argv) > 1 else "/output"
    )
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    # The line must run as written, and its output must be itself.
    compile(text, "<entry>", "exec")
    proc = subprocess.run(
        [sys.executable, "-c", text], capture_output=True, text=True
    )
    if proc.returncode != 0:
        raise SystemExit(f"entry failed to run: {proc.stderr.strip()}")
    if proc.stdout.rstrip("\n") != text:
        raise SystemExit("entry is not a quine: output differs from the line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars (verified quine)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
