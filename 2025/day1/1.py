#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
rows = [r.strip("\n") for r in advent_downloader(1)]
# rows = [r.strip("\n") for r in advent_opener("e.txt")]

counter = 50
hits = 0
moves = [ int(r[1:]) % 100 if r.startswith("R") else -int(r[1:]) for r in rows ]
for m in moves:
    counter += m
    counter %= 100
    if counter == 0:
        hits += 1

print(hits)
  