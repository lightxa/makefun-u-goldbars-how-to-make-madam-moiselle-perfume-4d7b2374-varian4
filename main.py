"""Madam Moiselle perfume, inspired-by DIY recipe, variant 4.

A staged-maceration 50 ml eau de parfum: the base notes macerate
alone for a week before the heart joins, and the bright top notes
go in last for only a day, so the citrus stays vivid instead of
fading into the base. Exact drop measures per 50 ml of alcohol,
a chill-and-filter finish, and a safety note. Pure stdlib,
deterministic, no network. Writes the entry text to
/output/entry.txt (UTF-8, 1-280 chars).

All fourteen public notes are named: top orange, mandarin,
bergamot, orange blossom; heart Turkish rose, jasmine, ylang
ylang, mimosa; base patchouli, white musk, vanilla, vetiver,
tonka, opoponax. The commercial formula is proprietary; this is
an original home recreation only.
"""

import os

ENTRY = (
    "Base: patchouli 3, vanilla 2, vetiver 2, tonka 2, opoponax 1, "
    "white musk 2 in 50ml alcohol; rest 7d. "
    "Heart: Turkish rose 4, jasmine 3, ylang ylang 2, mimosa 2; rest 3d. "
    "Top last: bergamot 6, orange 4, mandarin 3, orange blossom 2; "
    "rest 24h, chill, filter. Patch test; avoid sun."
)


def write_entry(path):
    """Write the recipe to path, enforcing the 1-280 char gate."""
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 chars, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return text


def main():
    text = write_entry("/output/entry.txt")
    print("wrote %d chars to /output/entry.txt" % len(text))


if __name__ == "__main__":
    main()
