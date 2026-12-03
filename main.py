"""Write the one-line sales pitch to /output/entry.txt (deterministic, stdlib only)."""
import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = "Dale, you've led 4,000 tours with no fire extinguisher; this one is $29, rated for campfires, and covers everything on the tour except the volcano."


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
