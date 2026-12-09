import os

# Fixed entry text, revised to name every scent layer.

ENTRY = "Inspired-by blend: bergamot, mandarin and orange blossom over rose, jasmine, ylang-ylang and mimosa, on patchouli, white musk, vanilla, vetiver, tonka and opoponax; dilute in perfumer's alcohol, rest three weeks, shake daily."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
