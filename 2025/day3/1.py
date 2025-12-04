#!/usr/bin/env python3
import sys
import re
import json
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
rows = [r.strip() for r in advent_downloader(3)]
# rows = [r.strip() for r in advent_opener("e.txt")]
items = []
for row in rows:
    max_val = '0'
    max_idx = 0
    second_max_val = '0'
    for i in range(len(row)-1):
        if row[i] > max_val:
            max_val = row[i]
            max_idx = i
    for i in range(max_idx + 1, len(row)):
        if row[i] > second_max_val:
            second_max_val = row[i]
    items.append(int(str(max_val) + str(second_max_val)))

print(sum(items))
