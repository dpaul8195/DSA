arr = [1, 1, 2, 3]

from typing import List


def findWays(arr: List[int], k: int) -> int:
    # Write your code here.
    def sol(s, total):
        if s == len(arr):
            if total == k:
                return 1
            else:
                return 0

        total += arr[s]
        l = sol(s + 1, total)
        total -= arr[s]
        r = sol(s + 1, total)
        return l + r

    return sol(0, 0)
