#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener

rows = [r.strip().split() for r in advent_downloader(6)]
sums = [map(int, i) for i in rows[:-1]]
operators = rows[-1]
sums = list(zip(*sums))

total = 0
for i, operator in enumerate(operators):
    if operator == "+":
        total += sum(sums[i])
    elif operator == "*":
        product = 1
        for x in sums[i]:
            product *= x
        total += product
print(total)