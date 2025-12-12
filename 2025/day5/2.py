#!/usr/bin/env python3
import sys
import re
sys.path.append("..")
from file_handler import advent_downloader, advent_opener

rows = [r.strip() for r in advent_downloader(5)]
# rows = [r.strip() for r in advent_opener("e.txt")]

newline_idx = rows.index("")

ranges_line = ",".join(rows[:newline_idx+1])

pattern = re.compile(r'(\d+)-(\d+)')
intervals = [tuple(map(int, m.groups())) for m in pattern.finditer(ranges_line)]

# Sort by start
intervals.sort(key=lambda x: x[0])

# Walk and count in one pass
total = 0
cur_start, cur_end = intervals[0]

for s, e in intervals[1:]:
    print(f"Processing range [{e} - {cur_end}]")
    if s > cur_end + 1:
        # Disjoint: close current and start a new one
        total += cur_end - cur_start + 1
        cur_start, cur_end = s, e
    else:
        # Overlapping or touching: extend current
        print(f"Extending end from {cur_end} to {max(cur_end,e)}")
        cur_end = max(cur_end, e)

# Add last interval
total += cur_end - cur_start + 1

print(total)
