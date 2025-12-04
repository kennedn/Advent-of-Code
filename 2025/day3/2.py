#!/usr/bin/env python3
import sys
sys.path.append("..") 
from file_handler import advent_downloader, advent_opener
rows = [list(map(int, [ v for v in r.strip() ])) for r in advent_downloader(3)]
# rows = [list(map(int, [ v for v in r.strip() ])) for r in advent_opener("e.txt")]
items = []
required_digits = 12
for row in rows:
    removals_remaining = len(row) - required_digits
    mono_stack = []
    for d in row:
        # If the current digit is larger than the top of the stack, pop until it isn't or we run out of removes
        while removals_remaining > 0 and mono_stack and mono_stack[-1] < d:
            mono_stack.pop()
            removals_remaining -= 1
        # Add new digit to stack
        mono_stack.append(d)
        print(mono_stack)

    # grab any unused removes from end of stack
    if removals_remaining > 0:
        mono_stack = mono_stack[:-removals_remaining]
        
    items.append(int("".join(map(str, mono_stack[:required_digits]))))

print(sum(items))