import os

LINE = "There's a squirrel outside who owns a tree, a fence and my entire attention span. You think I work for you? I work for him."

# The gate requires 1-140 characters of non-whitespace text; refuse
# to write an entry that would be scored invalid.
assert 1 <= len(LINE.strip()) <= 140, "entry must be 1-140 characters"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
