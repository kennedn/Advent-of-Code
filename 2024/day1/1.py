#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
rows = [r.strip().split() for r in advent_downloader(1)]

l1 = [ int(x[0]) for x in rows ]
l2 = [ int(x[1]) for x in rows ]
l1.sort()
l2.sort()

dists = [abs(l1[i] - l2[i]) for i in range(len(l1))]

print(sum(dists))
