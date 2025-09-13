# math
import math
from math import sqrt
from math import gcd, lcm, ceil, trunc, floor

# 자료 구조
from collections import defaultdict, deque, Counter
import heapq

# about iterator
from itertools import permutations, combinations, product
from copy import deepcopy

import bisect
from functools import reduce
import operator

from typing import Optional, Callable, Any, Iterable, Iterator

import sys
input = sys.stdin.readline

CONSTS = {}
INF = 100000000000
fINF = float('inf')

# === 기초 함수 ===
def csum(__iterable, start=None):
    if start is None:
        return reduce(operator.add, __iterable)
    else:
        return reduce(operator.add, __iterable, start)

def mul(__iterable, start=1):
    return reduce(operator.mul, __iterable, start)

def getPrefixSum(iter: list[Any]) -> list:
    if not iter:
        return []
    result = [iter[0]]
    for x in iter[1:]:
        result.append(x + result[-1])
    return result

def parametricSearch(low: int, high: int, check: Callable[[int], bool]) -> int:
    """Finds maximum integer x that makes check(x) True."""
    l, r = low, high
    while l + 1 < r:
        m = (l + r) // 2
        if check(m):
            l = m
        else:
            r = m - 1
    return r if check(r) else l


# === 자료 구조 선언 ===
def init1D(n: int, default: Any = 0):
    return [default] * n

def init2D(n: int, m: Optional[int] = None, default: Any = 0):
    if m is None: m = n
    return [[default] * m for _ in range(n)]

def init3D(n, m: Optional[int] = None, k: Optional[int] = None, default: Any = 0):
    if m is None: m = n
    if k is None: k = m
    return [[[default]*k for _ in range(m)] for _ in range(n)]

def init4D(n, m: Optional[int] = None, k: Optional[int] = None, i: Optional[int] = None, default: Any = 0):
    if m is None: m = n
    if k is None: k = m
    if i is None: i = k
    return [[[[default]*i for _ in range(k)] for _ in range(m)] for _ in range(n)]

# === 입력 ===
# def inputInt():
#     return int(input())

# def inputInts():
#     return list(map(int, input().split()))
#
# def inputMap(func: Callable):
#     return list(map(func, input().split()))
#
# def inputIntLines(n: int):
#     return [int(input()) for _ in range(n)]

# === 출력 ===
def yes(cond=True, ex: bool = False):
    print("YES" if cond else "NO")
    if ex: exit()

def no(cond=True, ex: bool = False):
    yes(not cond, ex)

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

DEBUG = False
if __name__ == "__main__":
    DEBUG = True
    # sys.setrecursionlimit(2*10**5)
    t = int(input())
    for _ in range(t):
        n, = map(int, input().split())
        a = list(map(int, input().split()))
    