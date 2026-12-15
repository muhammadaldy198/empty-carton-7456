"""Write the one line the fridge texts its owner at 3am."""

import os

LINE = (
    "Fridge here, 3am. You put the empty milk carton back. "
    "I now contain a lie and some cheese."
)


def main():
    assert 1 <= len(LINE) <= 160, "line must fit the 160-char gate"
    assert LINE.strip() and "\n" not in LINE, "one non-empty line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
