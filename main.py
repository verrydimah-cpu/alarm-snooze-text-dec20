"""Write the alarm clock's fifth-snooze text to /output/entry.txt."""

import os

ENTRY = (
    "Fifth snooze: I'm drafting 'sorry, traffic' for a commute that's "
    "one hallway, a cold floor, and you still under the blanket."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
