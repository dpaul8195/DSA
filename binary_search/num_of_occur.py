def find_first(arr, n, x):
    s = 0
    e = n - 1
    first = -1
    while(s <= e):
        i = s + (e - s) // 2
        if(arr[i] == x):
            first = i
            e = i - 1
        elif(arr[i] < x):
            s = i + 1
        else:
            e = i - 1

    return first


def find_last(arr, n, x):
    s = 0
    e = n - 1
    last = -1
    while s <= e:
        i = s + (e - s) // 2
        if arr[i] == x:
            last = i
            s = i + 1
        elif arr[i] < x:
            s = i + 1
        else:
            e = i - 1

    return last


def count(arr: list, n: int, x: int) -> int:

    return find_last(arr, n, x) - find_first(arr, n, x) + 1


arr = [1, 1, 1, 2, 2, 3, 3]
x = 1
n = 7

print(count(arr, n, x))
