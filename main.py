#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry."""

ENTRY = (
    "DIY inspired-by (not original): 10ml alcohol+2ml oils—top 30% "
    "orange/mandarin/bergamot/orange blossom, heart 40% Turkish "
    "rose/jasmine/ylang ylang/mimosa, base 30% patchouli/white "
    "musk/vanilla/vetiver/tonka/opoponax. Macerate 14d dark, shake "
    "daily. Patch-test; avoid sun/eyes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"Entry must be 1-280 chars, got {len(ENTRY)}"
    print(ENTRY)


if __name__ == "__main__":
    main()
