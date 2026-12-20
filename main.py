"""One packet, one genius upgrade."""
import os

LINE = (
    "A jammy six-minute egg, chili crisp and a knob of butter melted into "
    "the broth turn instant noodles into a glossy, spicy, restaurant-grade bowl."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
