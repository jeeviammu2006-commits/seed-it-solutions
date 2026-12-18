"""
Problem: Q0.35 - Check Divisibility by 3
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    n = int(input())
    if n % 3 == 0:
        print("The number is divisible by 3")
    else:
        print(f"The number is not divisible by 3 and gives a remainder {n % 3}")
  # Write your solution here
    pass

if __name__ == '__main__':
    main()
