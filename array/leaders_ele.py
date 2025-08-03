arr = [16, 17, 4, 3, 5, 2]

n = len(arr)
i = n - 1

ele = -1
result = list()

while(i >= 0):
    if(arr[i] >= ele):
        ele = arr[i]
        result.append(arr[i])
    i -= 1

result.reverse()
print(result)
