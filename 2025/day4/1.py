#!/usr/bin/env python3
import sys
import re
import json
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener

matrix = [r.strip() for r in advent_downloader(4)]
# matrix = [r.strip() for r in advent_opener("e.txt")]

directions = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
]

def in_bounds(x, y):
    return 0 <= x < len(matrix) and 0 <= y < len(matrix[0])


accessible = 0
for i, y in enumerate(matrix):
    for j, x in enumerate(y):
        if x == "@":
            count=0
            for direction in directions:
                di, dj = direction
                if in_bounds(i + di, j + dj) and matrix[i + di][j + dj] == "@":
                    count += 1
            if count < 4:
                accessible += 1
print(accessible)
