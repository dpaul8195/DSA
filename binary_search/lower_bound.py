def lower_bound(arr: list, n: int, x: int)-> int:
    s = 0
    e = n - 1
    i = s + (e - s) // 2

    while(s <= e):
        if(x <= arr[i]):
            e = i - 1
        elif(x == arr[i]):
            return i
        else:
            s = i + 1

        i = s + (e - s) // 2
    
    return i + 1


arr = [1, 2, 2, 3]
x = 0

print(lower_bound(arr, 4, x))
