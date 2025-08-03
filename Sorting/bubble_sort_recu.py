from typing import List


def bubbleSort(arr: List[int], n: int):
    # Your code goes here.
    if n == 1:
        return

    count = 0

    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]

            count += 1

    if count == 0:
        return

    bubbleSort(arr, n - 1)
