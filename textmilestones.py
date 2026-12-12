"""Print word-count milestones for a plain-text UTF-8 file."""
import argparse
import re
from pathlib import Path

WORD = re.compile(r"[^\W_]+(?:['’][^\W_]+)*")


def milestones(lines, step):
    """Yield (word total, 1-based line) each time the count hits a step."""
    if step < 1:
        raise ValueError('step must be positive')
    total = 0
    for number, line in enumerate(lines, 1):
        before = total
        total += sum(1 for _ in WORD.finditer(line))
        for target in range((before // step + 1) * step, total + 1, step):
            yield target, number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--step', type=int, default=100)
    args = parser.parse_args()
    try:
        with args.file.open(encoding='utf-8') as lines:
            for target, number in milestones(lines, args.step):
                print(f'{target}\t{number}')
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
