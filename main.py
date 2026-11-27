import argparse
from pathlib import Path


ENTRY = "I lost the bounty in the interview. They asked for a weakness and I gave them write access."


def main():
    parser = argparse.ArgumentParser(description="Write the contest entry.")
    parser.add_argument("destination", nargs="?", type=Path, default="/output/entry.txt")
    destination = parser.parse_args().destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
