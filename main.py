# Cold Tea, Cancelled Premiere: Typing Dots Trailer
# Writes the single-line entry to /output/entry.txt (UTF-8)
import os

ENTRY = "My tea went cold during your typing dots: a trailer so long, the film got cancelled before its premiere."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
