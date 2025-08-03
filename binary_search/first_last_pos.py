def lower_bound(arr: list, n: int, x: int) -> int:
    s = 0
    e = n - 1
    i = s + (e - s) // 2

    while s <= e:
        if x < arr[i]:
            e = i - 1
        elif i - 1 >= 0 and x == arr[i] and x == arr[i - 1]:
            e = i - 1
        elif x == arr[i]:
            return i
        else:
            s = i + 1

        i = s + (e - s) // 2

    return -1


def upper_bound(arr: list, n: int, x: int) -> int:
    s = 0
    e = n - 1
    i = s + (e - s) // 2

    while s <= e:
        if x > arr[i]:
            s = i + 1
        elif i + 1 < n and x == arr[i] and x == arr[i + 1]:
            s = i + 1
        elif x == arr[i]:
            return i
        else:
            e = i - 1

        i = s + (e - s) // 2

    return -1


def searchRange(nums: list[int], target: int) -> list[int]:
    return lower_bound(nums, len(nums), target), upper_bound(nums, len(nums), target)


nums = [5, 7, 7, 8, 8, 10]
target = 8

print(searchRange(nums, target))
