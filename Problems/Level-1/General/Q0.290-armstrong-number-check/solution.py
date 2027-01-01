"""
Problem: Q0.290 - Armstrong Number Check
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
  s=str(n)
  total=0
  for i in s:
    total+=int(i)**len(s)

  if total==n:
    print("Yes")
  else:
    print("No")
  pass

if __name__ == '__main__':
    main()
