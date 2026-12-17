"""
Problem: Q0.18 - Format Float with Variable Precision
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
    a, b= input().split()
    n = float(a)
    k = int(b)
    print(f"{n:.{k}f}")# Write your solution here
    pass

if __name__ == '__main__':
    main()
