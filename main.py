import os

# Fixed entry text, revised for deadpan understatement.

ENTRY = "refactor: rename one variable in 214 files, no behaviour change, please do not look at the diff"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
