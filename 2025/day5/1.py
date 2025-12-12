#!/usr/bin/env python3
import sys
import re
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener

def is_fresh(id, fresh_ids):
    for x, y in fresh_ids:
        if id >= x and id <= y:
            return True
    return False

rows = [r.strip() for r in advent_downloader(5)]
# rows = [r.strip() for r in advent_opener("e.txt")]
newline_idx = rows.index("")
ranges_line = ",".join(rows[:newline_idx+1])
ids = list(map(int, rows[newline_idx+1:]))

fresh_ids = []
pattern = re.compile(r'(\d+)-(\d+),')
for match in re.finditer(pattern, ranges_line):
    fresh_ids.extend([list(map(int, match.groups()))])


print(sum(is_fresh(i, fresh_ids) for i in ids))
