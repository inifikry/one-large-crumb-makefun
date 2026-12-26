import os

LINE = (
    "My crumb sensor classified the last mince pie as one large crumb, "
    "so my 6 a.m. tidy routine ate the evidence while you posed "
    "in matching pyjamas."
)


def main():
    # Gate: one line of 1-160 characters, not only white space.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
