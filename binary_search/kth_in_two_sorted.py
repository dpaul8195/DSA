def solution(arr1, arr2, k):
    i = 0
    j = 0
    n = len(arr1)
    m = len(arr2)
    count = 0
    while(i < n and j < m):
        if(arr1[i] <= arr2[j]):
            i += 1
            count += 1
            if(count == k):
                return arr1[i - 1]
        else:
            j += 1
            count += 1
            if count == k:
                return arr2[j - 1]

arr1 =  [2, 3, 45]
arr2 = [4, 6, 7, 8]
k = 4

print(solution(arr1, arr2, k))
