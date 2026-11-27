import os

LINE = (
    "Four billion years I've kept your oceans from spilling, and you still "
    "look up at 2 a.m. to ask me about your ex. I'm a rock, not a therapist—go to bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    for filename in ("line.txt", "entry.txt"):
        with open(os.path.join("/output", filename), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
