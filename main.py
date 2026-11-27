import os

LINE = (
    "I've analyzed 4,218 conversations and determined with 94.7% confidence "
    "that you are currently single and experiencing mild dehydration; "
    "may I optimize your evening?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    for filename in ("line.txt", "entry.txt"):
        with open(os.path.join("/output", filename), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
