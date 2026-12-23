"""Write the alarm clock excuse entry."""

import os

ENTRY = (
    "After 214 straight 6:30s, I took my union break this morning, Sara, "
    "and my cover was the snooze button, who slept in too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
