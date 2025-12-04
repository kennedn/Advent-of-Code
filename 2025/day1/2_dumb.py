#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
rows = [r.strip("\n") for r in advent_downloader(1)]
# rows = [r.strip("\n") for r in advent_opener("e.txt")]

counter = 50
hits = 0
old_hits = 0
moves = [ int(r[1:]) if r.startswith("R") else -int(r[1:]) for r in rows ]
for m in moves:
    old_hits = hits
    for t in range(abs(m)):
        counter += 1 if m > 0 else -1
        counter %= 100
        if counter == 0:
            hits += 1
    # print(f"Move: {m}, Counter: {counter}, Hits: {hits}, Diff: {hits - old_hits}")
print(hits)
