import os

NOTE = (
    "Priya, my fault: Marcus threw me over Mrs Alvarez's fence "
    "at 6:30 again, so she adopted me "
    "and Marcus only gets weekend visits."
)


def main():
    assert 1 <= len(NOTE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
        f.write("\n")


if __name__ == "__main__":
    main()
