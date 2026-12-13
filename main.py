import os

SENTENCE = (
    "$46,850 on Friday Dec 18: funding stayed positive through the "
    "$48,200 rejection, so unflushed longs get liquidated through $46,900."
)


def main() -> None:
    assert len(SENTENCE) <= 160 and "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
