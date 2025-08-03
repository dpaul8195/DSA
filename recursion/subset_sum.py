from sys import *
from collections import *
from math import *

from typing import List


def subsetSum(num: List[int]) -> List[int]:
    # Write your code here.
    def sol(s, total):
        if s == len(num):
            result.append(total)
            return

        sol(s + 1, total + num[s])
        sol(s + 1, total)

    result = []
    sol(0, 0)
    return sorted(result)

print(subsetSum([2, 1, 3]))