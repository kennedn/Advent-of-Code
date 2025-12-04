#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
rows = [r.strip().split() for r in advent_downloader(1)]
# rows = [r.strip().split() for r in advent_opener("e.txt")]

l1 = [ int(x[0]) for x in rows ]
l2 = [ int(x[1]) for x in rows ]

freq = {}

for v in l2:
    freq[v] = freq.get(v, 0) + 1

all_occurances = [v*freq.get(v, 0) for v in l1]

print(sum(all_occurances))
