import sys
import json

from config import CONFIG
from pipeline import process_line


def main() -> None:
    state = CONFIG["initial_state"]

    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue

        output, state = process_line(line, state, CONFIG)
        print(json.dumps(output, ensure_ascii=False))


if __name__ == "__main__":
    main()