import sys
from pathlib import Path


def count_waitlist(path: Path) -> int:
    with path.open(encoding="utf-8") as signups:
        return sum(line.strip() == "waitlist" for line in signups)


if __name__ == "__main__":
    print(count_waitlist(Path(sys.argv[1])))
