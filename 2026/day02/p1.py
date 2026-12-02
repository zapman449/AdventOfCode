#!/usr/bin/env python3

import collections
import fileinput
# import functools
# import math
# import pprint
import typing


def parse_input() -> str:
    out1: str = ""
    for line in fileinput.input():
        out1 = line.strip()
    return out1


def build_map() -> typing.Dict[typing.Tuple[str, str], int]:
    map: typing.Dict[typing.Tuple[str, str], int] = {}
    given = "roygbvroygbv"
    for c1 in "roygbv":
        for c2 in "roygbv":
            i1 = given.find(c1)
            i2 = given[i1+1:].find(c2) + i1 + 1
            map[(c1, c2)] = i2 - i1
            # print(f"{c1=}, {c2=}, {i1=}, {i2=}, {map[(c1, c2)]=}")
    return map


def process(input: str, map: typing.Dict[typing.Tuple[str, str], int]) -> int:
    result = 0
    current = "r"
    for c in input:
        # print(current, "->", c)
        result += map[(current, c)]
        current = c
    return result


def process2(input: str, map: typing.Dict[typing.Tuple[str, str], int]) -> typing.Tuple[int, str]:
    d = collections.defaultdict(int)
    for c in input:
        d[c] = d[c] + 1
    rearrange = ""
    for c in "rvbgyo":  # hand calculated, greatest distance from previous
        rearrange += c * d[c]

    return process(rearrange, map), rearrange


def run_tests(map: typing.Dict[typing.Tuple[str, str], int]):
    success = True
    for tin, tout in [('obbvb', 16),
                      ('roygbv', 11),
                      ('vbgyor', 30),
                      ('vvvvvv', 35)]:
        rout = process(tin, map)
        if tout == rout:
            print(f"good: {tin} want {tout} got {rout}")
        else:
            print(f"BAD:  {tin} want {tout} got {rout}")
            success = False
    for tin, tout in [("rybryb", 32),
                      ("vrvbvg", 33),
                      ("groovyyoyo", 55),
                      ("roygbvroygbvroygbv", 103)]:
        rout, rearrange = process2(tin, map)
        if tout == rout:
            print(f"good: {tin} want {tout} got {rout} -- {rearrange=}")
        else:
            print(f"BAD:  {tin} want {tout} got {rout} -- {rearrange=}")
            success = False
    if not success:
        raise ValueError
    print()


def main() -> None:
    map = build_map()
    # pprint.pprint(map)
    p1_tally = 0
    p2_tally = 0
    input1 = parse_input()
    run_tests(map)
    p1_tally = process(input1, map)
    p2_tally, _ = process2(input1, map)
    print(f"final {p1_tally=} {p2_tally=}")

if __name__ == "__main__":
    main()
