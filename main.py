import os
from pathlib import Path

# Entropy check: 4 i + 4 s + 2 p + 1 m = 11 letters; H = 1.823067982273661 bits.
# Shannon entropy of 'mississippi' in bits, in one line: for each distinct
# letter, -p*log2(p) summed over the letter counts. 'mississippi' has
# 4 i's, 4 s's, 2 p's and 1 m in 11 letters, so the line prints
# 1.823067982273661. Swap the word to measure any other text.
ENTRY_TEXT = "print((lambda s:-sum(c/len(s)*__import__('math').log2(c/len(s)) for c in __import__('collections').Counter(s).values()))('mississippi'))"


def resolve_output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    target = raw.strip() or "/output"
    return Path(target)


def main():
    folder = resolve_output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    entry_path = folder / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
