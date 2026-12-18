"""
Problem: Q0.48 - Simple Arithmetic Expression Evaluator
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
    a, op, b = input().split()
    a, b= int(a), int(b)
    if op == '+': print(a + b)
    elif op == '-': print(a - b)
    elif op == '*': print(a * b)
    elif op == '/': print(int(a/b))# Write your solution here
    pass

if __name__ == '__main__':
    main()
