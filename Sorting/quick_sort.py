from os import *
from sys import *
from collections import *
from math import *


def Pivot(arr, low, high):
    p = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] < p:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def sort(arr, low, high):
    if low < high:
        p = Pivot(arr, low, high)
        sort(arr, low, p - 1)
        sort(arr, p + 1, high)


def quickSort(arr):
    # Write the function here.
    low = 0
    high = len(arr) - 1
    sort(arr, low, high)
    return arr
