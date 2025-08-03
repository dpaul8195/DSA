from os import *
from sys import *
from collections import *
from math import *

from typing import List


def insertionSort(n: int, arr: List[int]) -> None:
    if n <= 1:
        return

    insertionSort(n - 1, arr)

    i = n - 2
    key = arr[n - 1]
    while i >= 0 and key < arr[i]:
        arr[i + 1] = arr[i]
        i -= 1

    arr[i + 1] = key
