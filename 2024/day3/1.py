#!/usr/bin/env python3
import sys
import re
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
line = "do()" + "".join(advent_downloader(3)) + "don't()"
# line = "do()" + "".join(advent_opener("e.txt")) + "don't()"

outer_pattern = re.compile(r"do\(\).*?don't\(\)", re.DOTALL)
lines = re.findall(outer_pattern, line)

pattern = re.compile(r'mul\((\d+),(\d+)\)')
matches = []
for l in lines:
    for match in re.finditer(pattern, l):
        x, y = map(int, match.groups())
        matches.append(x*y)
print(sum(matches))