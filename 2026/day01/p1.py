#!/usr/bin/env python3

import collections
import fileinput
#import functools
#import math
import typing


def parse_input() -> typing.Dict[int, int]:
    out = collections.defaultdict(int)
    for line in fileinput.input():
        uline = line.strip()
        n = int(uline)
        out[n] = out[n] + 1
    return out


def main() -> None:
    p1_tally = 1
    p2_tally = 1
    idx_count = parse_input()
    d = list(sorted(idx_count.items(), key=lambda item: item[1]))
    for k, _ in d[-3:]:
        p1_tally = p1_tally * k
    for k, _ in d[:3]:
        p2_tally = p2_tally * k
    print(f"final {p1_tally=} {p2_tally=}")

if __name__ == "__main__":
    main()
