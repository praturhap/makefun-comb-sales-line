import os

ENTRY = "Dale, you've led 4,000 tours with no fire extinguisher; this one is $29, rated for campfires, and covers everything on the tour except the volcano."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
