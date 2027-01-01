"""
Problem: Q0.240 - Check Consecutive Elements in Array
Category: Arrays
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
  if max(a)-min(a)+1==n and len(set(a))==n:
    print("Yes")
  else:
    print("No")
    pass

if __name__ == '__main__':
    main()
