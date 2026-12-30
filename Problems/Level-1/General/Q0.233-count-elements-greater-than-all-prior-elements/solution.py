"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
  n=int(input())
  a=list(map(int,input().split()))
  
  
  count=0
  m=0

  
  for x in a:
    if x>m:
      count+=1
      m=x
  print(count)
  pass

if __name__ == '__main__':
    main()
