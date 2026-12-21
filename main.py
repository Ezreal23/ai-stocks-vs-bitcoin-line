"""Write a one-line AI-stocks-vs-Bitcoin call to /output/entry.txt."""

import os

LINE = (
    "Bitcoin will beat AI stocks over the next 12 months: AI must earn back "
    "a trillion-dollar capex bill, while Bitcoin needs only liquidity "
    "chasing fixed supply."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
