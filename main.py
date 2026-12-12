import os

LINE = (
    "refactor: all timestamps are UTC now, including the ones users "
    "typed in; their birthdays have moved, slightly."
)


def main():
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
