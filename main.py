#!/usr/bin/env python3
"""Write one funny excuse line to the entry file."""

import os

LINE = "Charger. Ten seconds. Or I send your unsent 3 a.m. love confessions to the family group chat. Tick tock, genius."


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = "./entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
