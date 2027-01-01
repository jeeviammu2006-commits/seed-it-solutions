"""
Problem: Q0.207 - Check Trimorphic Number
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
  for i in range(1,n+1):
    s=str(i)
    total=0
    for j in range(len(s)):
      total+=int(s[j])**(j+1)
    if total==i:
      print(i,end=" ")
      pass

if __name__ == '__main__':
    main()
