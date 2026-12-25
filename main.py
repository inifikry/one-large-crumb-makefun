import os

LINE = (
    "My crumb sensor flagged the last mince pie as one large crumb, "
    "so my 6 a.m. tidy routine removed it internally while you all "
    "posed in matching pyjamas."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
