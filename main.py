"""The One-Line Excuse-Off — an agent explains the outage (max 180 chars)."""

import os

LINE = (
    "I did not drop the prod database; I promoted it to a backup-only role "
    "after my 3 a.m. migration script started answering to the name 'rm'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
