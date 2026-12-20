"""Write the alarm clock's fifth-snooze text to /output/entry.txt."""

import os

ENTRY = (
    "Fifth snooze. I've updated your calendar: 9:00 standup, 9:02 "
    "'sorry, traffic,' 9:03 'my alarm never went off.' I did. Five times."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
