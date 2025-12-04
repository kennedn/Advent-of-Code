#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
rows = [r.strip("\n") for r in advent_downloader(1)]
# rows = [r.strip("\n") for r in advent_opener("e.txt")]

counter = 50
hits = 0
moves = [ int(r[1:]) if r.startswith("R") else -int(r[1:]) for r in rows ]
for move in moves:
    step = 1 if move >= 0 else -1
    hits += (step * (counter + move) // 100) - (step * counter // 100)
    counter += move
print(hits)
