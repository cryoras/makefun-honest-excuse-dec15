# The excuse admits a bad estimate, which a boss can actually accept.
# "Focused hours" versus "a normal week" carries the whole twist:
# meetings, messages and interruptions are implied, never spelled out.
import os

TEXT = "Sorry, I estimated it in focused hours, then had a normal week."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
