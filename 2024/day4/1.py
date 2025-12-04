#!/usr/bin/env python3
import sys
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

counter = 0
for i, y in enumerate(matrix):
    for j, x in enumerate(y):
        if x == "X":
            for direction in directions:
                di, dj = direction
                candidate = ""
                for k in range(len("XMAS")):
                    candidate += matrix[i + di*k][j + dj*k] if in_bounds(i + di*k, j + dj*k) else ""
                if candidate == "XMAS":
                    counter += 1


print(counter)