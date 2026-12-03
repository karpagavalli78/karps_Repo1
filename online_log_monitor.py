import re
from collections import Counter

LOG_PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(?P<level>INFO|WARNING|ERROR) "
    r"(?P<message>.*)"
)

counts = Counter()

print("Paste log lines, one per line. Type END when finished:")

while True:
    line = input()

    if line.strip().upper() == "END":
        break

    match = LOG_PATTERN.match(line.strip())

    if not match:
        print(f"Unmatched line: {line}")
        continue

    entry = match.groupdict()
    counts[entry["level"]] += 1
    print(f'{entry["timestamp"]} | {entry["level"]}: {entry["message"]}')

print("Totals:", dict(counts))