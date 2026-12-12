"""The 3 A.M. Refactor Commit Message — writes to /output/entry.txt."""
import os

TEXT = (
    "refactor: replaced the billing module, three helpers and one haunted "
    "cron job with a single function, deleted 9,000 lines; all 412 tests pass."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, "entry must fit the 160-character gate"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
