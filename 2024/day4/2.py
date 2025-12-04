#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
matrix = [r.strip() for r in advent_downloader(4)]
# matrix = [r.strip() for r in advent_opener("e.txt")]

# Upper-left to lower-right and upper-right to lower-left
directions = [
    [(-1, -1),( 1,  1)],
    [(-1,  1),( 1, -1)]
]

def in_bounds(x, y):
    return 0 <= x < len(matrix) and 0 <= y < len(matrix[0])

counter = 0
for i, y in enumerate(matrix):
    for j, x in enumerate(y):
        if x != "A":
            continue
        x_count = 0
        for direction in directions:
            candidate = ""
            for di, dj in direction:
                candidate +=  matrix[i + di][j + dj] if in_bounds(i + di, j + dj) else ""
            if candidate == "MS" or candidate == "SM":
                x_count += 1
        if x_count == 2:
            counter += 1 


print(counter)