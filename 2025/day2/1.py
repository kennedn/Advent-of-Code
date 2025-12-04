#!/usr/bin/env python3
import sys
import re
import json
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
line = advent_downloader(2)[0]
# line = advent_opener("e.txt")[0]

def repeats(s):
    mid = len(s) // 2
    if s[:mid] == s[mid:]:
        return True
    return False


pattern = re.compile(r'(\d+)-(\d+)(?:,|$)')
r = []
for match in re.finditer(pattern, line):
    x, y = map(int, match.groups())
    r.extend(i for i in range(x, y + 1) if repeats(str(i)))
    # print(json.dumps({"x": x, "y": y, "result": r}))

print(sum(r))