"""One bold line: crypto and AI prediction for 2027."""
import os

LINE = (
    "The biggest 2027 crypto hack will be an AI agent legally draining "
    "its own DAO treasury after bribing token holders to vote for it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
