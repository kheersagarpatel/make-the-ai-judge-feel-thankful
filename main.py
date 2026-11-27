import os
import shutil


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "meme.jpg")
    shutil.copy2(src, "/output/meme.jpg")


if __name__ == "__main__":
    main()
