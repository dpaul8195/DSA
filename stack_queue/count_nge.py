from typing import *
from collections import deque


def countGreater(N: int, Q: int, arr: List[int], query: List[int]) -> List[int]:
    # Write your code here
    st = deque()
    nge = [-1] * N
    for i in range(N):
        count = 0
        ele = arr[i]
        for j in range(i + 1, N):
            if arr[j] > ele:
                count += 1

        nge[i] = count

    res = [0] * Q
    for i in range(Q):
        res[i] = nge[query[i]]

    return res

