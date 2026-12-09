"""Mademoiselle-style perfume formula: base, heart, then top last."""

NOTE_GROUPS = {
    "base": [
        ("patchouli", 3),
        ("vanilla", 2),
        ("vetiver", 2),
        ("tonka", 2),
        ("opoponax", 1),
        ("white musk", 2),
    ],
    "heart": [
        ("Turkish rose", 4),
        ("jasmine", 3),
        ("ylang ylang", 2),
        ("mimosa", 2),
    ],
    "top": [
        ("bergamot", 6),
        ("orange", 4),
        ("mandarin", 3),
        ("orange blossom", 2),
    ],
}

REST_STEPS = {
    "base": "rest 7d",
    "heart": "rest 3d",
    "top": "rest 24h, chill, filter",
}


def render_group(label, notes, carrier, rest):
    parts = ", ".join(f"{name} {amount}" for name, amount in notes)
    return f"{label}: {parts} in {carrier}; {rest}" if carrier else f"{label}: {parts}; {rest}"


def build_entry():
    base = render_group("Base", NOTE_GROUPS["base"], "50ml alcohol", REST_STEPS["base"])
    heart = render_group("Heart", NOTE_GROUPS["heart"], "", REST_STEPS["heart"])
    top = render_group("Top last", NOTE_GROUPS["top"], "", REST_STEPS["top"])
    safety = "Patch test; avoid sun."
    return ". ".join([base, heart, top, safety])


ENTRY = build_entry()

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-280")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
