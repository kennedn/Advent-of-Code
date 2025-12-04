#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
rows = [list(map(int, r.strip().split())) for r in advent_downloader(2)]
# rows = [list(map(int, r.strip().split())) for r in advent_opener("e.txt")]

def valid_row(levels):
    ascending = True if levels[0] < levels[1] else False
    for i in range(len(levels)-1):
        divergence = abs(levels[i] - levels[i+1])
        if divergence > 3 or divergence < 1:
            return False
        if levels[i] < levels[i+1] and not ascending:
            return False
        if levels[i] > levels[i+1] and ascending:
            return False
    return True

safe_rows = 0
for levels in rows:
    if valid_row(levels):
        safe_rows += 1
        continue
    variants = [valid_row(levels[:i] + levels[i+1:]) for i in range(len(levels))]
    if any(variants):
        safe_rows += 1
        continue
print(safe_rows)