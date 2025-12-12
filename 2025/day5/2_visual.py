#!/usr/bin/env python3
import sys
import re
sys.path.append("..")
from file_handler import advent_downloader, advent_opener

def parse_intervals(rows):
    newline_idx = rows.index("")
    ranges_line = ",".join(rows[:newline_idx+1])

    pattern = re.compile(r'(\d+)-(\d+)')
    intervals = [tuple(map(int, m.groups())) for m in pattern.finditer(ranges_line)]

    intervals.sort(key=lambda x: x[0])
    return intervals

def draw_interval(label, start, end, offset, width):
    """Draw a single interval as ASCII on a fixed-width line."""
    line = [' '] * width
    # Clip to visible window
    s_idx = max(start - offset, 0)
    e_idx = min(end - offset, width - 1)
    for i in range(s_idx, e_idx + 1):
        line[i] = '#'
    print(f"{label:>10}: {''.join(line)}  [{start},{end}]")

def visualise_sweep(intervals):
    """Run the sweep with visualisation for small inputs."""
    if not intervals:
        print("No intervals.")
        return

    # Determine bounds for drawing
    min_x = min(s for s, _ in intervals)
    max_x = max(e for _, e in intervals)
    span  = max_x - min_x + 1

    # Only draw an ASCII number line if the span is reasonably small
    DRAW = span <= 80 and len(intervals) <= 30

    total = 0
    cur_start, cur_end = intervals[0]

    print("\n=== START SWEEP VISUALISATION ===")
    print(f"Initial interval: [{cur_start},{cur_end}]")
    if DRAW:
        draw_interval("current", cur_start, cur_end, min_x, span)
    print(f"total = {total}\n")

    for idx, (s, e) in enumerate(intervals[1:], start=1):
        print(f"--- Step {idx}: process interval [{s},{e}] ---")
        if DRAW:
            draw_interval("current", cur_start, cur_end, min_x, span)
            draw_interval("incoming", s, e, min_x, span)

        if s > cur_end + 1:
            # Disjoint: close current and start a new one
            block_len = cur_end - cur_start + 1
            total += block_len
            print(f"Disjoint from current. "
                  f"Closing [{cur_start},{cur_end}] (len={block_len}).")
            print(f"total -> {total}")
            cur_start, cur_end = s, e
            print(f"New current = [{cur_start},{cur_end}]")
        else:
            # Overlapping or touching: extend current
            old_end = cur_end
            cur_end = max(cur_end, e)
            print(f"Overlaps or touches current. "
                  f"Extending end from {old_end} to {cur_end}.")
            print(f"Current merged = [{cur_start},{cur_end}]")

        if DRAW:
            print()
    # Close final block
    block_len = cur_end - cur_start + 1
    total += block_len
    print(f"\nClosing final interval [{cur_start},{cur_end}] (len={block_len}).")
    print(f"FINAL total = {total}")
    print("=== END SWEEP VISUALISATION ===\n")

    return total

def count_fresh_ids(intervals):
    """One-pass counting without debug printing (for the real run)."""
    if not intervals:
        return 0

    total = 0
    cur_start, cur_end = intervals[0]

    for s, e in intervals[1:]:
        if s > cur_end + 1:
            # Disjoint: close current and start a new one
            total += cur_end - cur_start + 1
            cur_start, cur_end = s, e
        else:
            # Overlapping or touching: extend current
            cur_end = max(cur_end, e)

    # Add the last interval
    total += cur_end - cur_start + 1
    return total


if __name__ == "__main__":
    rows = [r.strip() for r in advent_downloader(5)]
    # rows = [r.strip() for r in advent_opener("e.txt")]  # use this for example file

    intervals = parse_intervals(rows)

    # Optional: run visualisation for small example input
    # Comment this out if you do not want the visual debug spam.
    _ = visualise_sweep(intervals)

    # Actual answer (quiet, efficient)
    answer = count_fresh_ids(intervals)
    print(answer)
