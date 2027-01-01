"""
Problem: Q0.228 - Second Largest Element in Array
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
  n=int(input())
  a=list(map(int,input().split()))
  a=sorted(set(a))
  print(a[-2])
  pass

if __name__ == '__main__':
    main()
