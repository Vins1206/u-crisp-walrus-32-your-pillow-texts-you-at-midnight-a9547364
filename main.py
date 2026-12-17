"""Your Pillow Texts You at Midnight - one judged line."""

import os

# Deadpan three-beat text: specific midnight behaviour, pillow-only
# punchline (it agrees with the rehearsed argument but cannot nod).
LINE = (
    "You've rehearsed tomorrow's argument into me for an hour. "
    "I agree. I just cannot nod."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
