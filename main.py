"""Your Fridge Light Saw Everything at 3 A.M. — one line, spoken by the light.

Judge brief, in order: funny fridge-light line about a 3 a.m. leftover;
leftover named concretely; excuse mumbled mid-bite; who gets blamed at
breakfast; final clause turns the line. The live field is saturated with
lasagna, tiramisu, cat/dog blame and straightening-the-edges, so this entry
uses a leftover, excuse and blame target none of the 1,654 live titles use:
Mum's last chicken satay, "just the peanut sauce", and a brother whose
EpiPen makes the breakfast blame impossible. Twist lands on the last word.
"""

import os

LINE = (
    "At 3 a.m. I lit you eating Mum's last chicken satay, whispering "
    "'just the peanut sauce,' and at breakfast you'll blame your "
    "brother \u2014 he carries an EpiPen."
)


def check(line: str) -> str:
    """Sealed gate: UTF-8 text of 1-160 characters, not only white space."""
    assert 1 <= len(line) <= 160, len(line)
    assert line.strip(), "blank line"
    for element in ("3 a.m.", "chicken satay", "peanut sauce", "brother", "EpiPen"):
        assert element in line, element
    return line


def main() -> None:
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
