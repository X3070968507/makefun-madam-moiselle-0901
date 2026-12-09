#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry."""

ENTRY = (
    "Inspired-by DIY, not original: 18% top (orange, mandarin, "
    "bergamot, orange blossom), 42% heart (Turkish rose, jasmine, "
    "ylang ylang, mimosa), 40% base (patchouli, white musk, vanilla, "
    "vetiver, tonka, opoponax) in alcohol; macerate 3 weeks dark, "
    "patch-test first."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"Entry must be 1-280 chars, got {len(ENTRY)}"
    print(ENTRY)


if __name__ == "__main__":
    main()
