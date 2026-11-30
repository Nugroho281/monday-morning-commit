"""The Monday Morning Commit Message — make.fun entry.

Writes one commit-message line to /output/entry.txt, exactly as the
competition gate requires: UTF-8 text, 1-200 characters, no trailing
newline. Pure Python standard library only; no network, no file access
outside the repository, no third-party packages.
"""

import os

LINE = (
    "fix: Monday outage: the health check passed all weekend because "
    "it was pinging the staging DB we deleted in March"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
