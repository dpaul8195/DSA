def getFloorAndCeil(a, n, x):
    # Write your code here.

    s = 0
    e = n - 1
    i = s + (e - s) // 2

    while s <= e:
        if x > a[i]:
            s = i + 1
        elif x == a[i]:
            return a[i], a[i]
        else:
            e = i - 1

        i = s + (e - s) // 2

    if i == -1:
        return i, a[i + 1]
    else:
        if i + 1 < n:
            return a[i], a[i + 1]
        else:
            return a[i], -1


a = [3, 4, 4, 7, 8, 10]
n = 6
x = 8
print(getFloorAndCeil(a, n, x))
