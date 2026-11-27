import os

ENTRY = "phonetic\n"

WORD = ENTRY.rstrip("\n")
assert WORD.isalpha(), "entry must be a single word"
assert " " not in WORD, "entry must be one word only"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
