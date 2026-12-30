"""Per line, print true when (), [] and {} are balanced and nested."""

import glob
import os

MATCH = {41: 40, 93: 91, 125: 123}
OPENERS = (40, 91, 123)


def balanced(line):
    stack = []
    for byte in line:
        if byte in OPENERS:
            stack.append(byte)
        elif byte in MATCH:
            if not stack or stack[-1] != MATCH[byte]:
                return False
            stack.pop()
    return not stack


def main():
    paths = glob.glob("/input/*")
    if not paths:
        return
    src = paths[0]
    with open(src, "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = b"".join(b"true\n" if balanced(line) else b"false\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    dst = "/output" + src[6:-2] + "out"
    with open(dst, "wb") as f:
        f.write(out)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
