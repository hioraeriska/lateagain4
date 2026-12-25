import os

LINE = (
    "Sorry I'm late — at 6:40 my alarm asked for five minutes, "
    "I said yes, and by 8:15 it had unionized the snooze button."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
