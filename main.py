import os

# Winner-study style: 87 chars, one image, punchline in the last
# three words. "Seniority / outranks" borrows office language, so
# the excuse sounds like it was filed through proper channels.
LINE = (
    "Sorry I'm late — I was delayed by a goose with seniority, "
    "and honestly, it outranks me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
