"""Count CSV fields by removing quoted stretches before counting commas.

Doubled quotes are consumed as a pair only while inside a quoted stretch.
Odd quote runs can leave a stretch unterminated, in which case it consumes
through end of line; even runs can close it. Each line starts with fresh quote
state, matching the scanner.
"""

import os
import re
from pathlib import Path


_QUOTED_STRETCH = re.compile(rb'"(?:[^"]|"")*(?:"|$)')


def main():
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR") or "/input")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")

    input_path = sorted(input_dir.glob("*.in"))[0]
    data = input_path.read_bytes()

    if not data:
        lines = []
    else:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()

    quoted_stretch = _QUOTED_STRETCH
    sub = quoted_stretch.sub
    result = []
    append = result.append

    for line in lines:
        comma_count = line.count(b",")
        if not comma_count:
            append(b"1\n")
        elif b'"' in line:
            append(b"%d\n" % (sub(b"", line).count(b",") + 1))
        else:
            append(b"%d\n" % (comma_count + 1))

    output_path = output_dir / (input_path.stem + ".out")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(b"".join(result))


if __name__ == "__main__":
    main()
