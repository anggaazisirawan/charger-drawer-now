"""Last words from a phone watching its final percent drain.

The joke is structured as a deathbed speech that collapses into
household directions: forgiveness first, dignity second, and then
three clipped words pointing at the charger, because a dying phone
has no time left for full sentences.
"""

import os

# Forgiven offences, in escalating order of owner guilt.
GRIEVANCES = ["the drops", "the rice bowl", "the 4 a.m. scrolling"]

OPENING = "One percent left: I forgive"
PLEA = "just don't replace me before I'm cold."
DIRECTIONS = "Charger. Drawer. Now."

MAX_CHARS = 159


def last_words() -> str:
    forgiven = ", ".join(GRIEVANCES[:-1]) + f", {GRIEVANCES[-1]}"
    line = f"{OPENING} {forgiven} — {PLEA} {DIRECTIONS}"
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over {MAX_CHARS}")
    if "percent" not in line or not line.endswith(DIRECTIONS):
        raise ValueError("the battery stakes or the directions went missing")
    return line


def main() -> None:
    line = last_words()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)}-char last line to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
