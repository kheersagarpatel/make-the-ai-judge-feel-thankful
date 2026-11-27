import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    message = (
        "My AI agent has 100% confidence, 0% memory, and the uncanny ability "
        "to turn a one-line typo into a three-file architectural refactor."
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(message)


if __name__ == "__main__":
    main()
