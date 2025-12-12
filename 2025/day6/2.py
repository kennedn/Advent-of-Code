#!/usr/bin/env python3
import sys
import re
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener


def tokenize(row, column_lens):
    """
    Extract column-aligned values from a row using pre-calculated column widths.
    Each column is `width` chars of whitespace/digits followed by one separator whitespace.
    """
    out = []
    pos = 0

    for width in column_lens:
        pattern = re.compile(rf"([\s\d]{{{width}}})\s") 
        m = pattern.match(row, pos)
        if not m:
            break
        out.append(m.group(1))
        pos = m.end()
    return out

# rows = advent_opener("e.txt")
rows = advent_downloader(6)

operators = rows[-1].split() # Last row contains operators to use
sums = rows[:-1] # All other rows constitute a table of cephalopod numbers

# Calculate maximum digit width for each column
column_widths = [max(map(len, l)) for l in list(zip(*[s.strip().split() for s in sums]))]

# Get space aligned values for each row, then rotate to work column-wise
sums = zip(*[tokenize(s, column_widths) for s in sums])

# Read vertical digits per column and convert to integers to recover cephalopod numbers
sums = [[int("".join(c)) for c in zip(*sum)] for sum in sums]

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