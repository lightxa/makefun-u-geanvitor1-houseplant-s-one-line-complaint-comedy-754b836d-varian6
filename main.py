"""Houseplant's one-line complaint: a one-star review after a dry week."""

LINE = (
    "One star: great light, zero water, and a front-row view "
    "of the full watering can. Would not photosynthesize here again."
)


def main() -> None:
    import os

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
