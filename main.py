"""Sum of squares of the even integers on one line.

The grader places the test line in the only file under /input
(/input/<id>.in) and reads the answer from /output/<id>.out.
Integers may have up to 1000 digits and there may be up to
500,000 of them, so parity is decided from the last decimal
digit of each token: odd tokens are skipped without ever being
converted, and even tokens are squared with Python's exact
big integers.
"""

import os
import sys

EVEN_LAST_DIGITS = frozenset((48, 50, 52, 54, 56))  # '0' '2' '4' '6' '8'


def even_square_sum(data: bytes) -> int:
    if data.startswith(b"\xef\xbb\xbf"):  # tolerate a leading BOM
        data = data[3:]
    total = 0
    even_digits = EVEN_LAST_DIGITS
    for token in data.split():
        if token[-1] in even_digits:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(input_dir):
        entries = [e.name for e in os.scandir(input_dir) if e.is_file()]
        names = [n for n in entries if n.endswith(".in")] or entries
        name = sorted(names)[0]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = str(even_square_sum(data)) + "\n"
        os.makedirs(output_dir, exist_ok=True)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(answer)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(even_square_sum(data)) + "\n")


if __name__ == "__main__":
    main()
