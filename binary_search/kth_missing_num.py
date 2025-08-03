def solution(arr, k):

    s = 0
    e = len(arr) - 1

    while(s <= e):
        m = s + (e - s) // 2
        if(arr[m] - (m + 1) < k):
            s = m + 1
        else:
            e = m - 1
        
        return k + e + 1



arr = [5, 6, 7, 8, 9]
k = 9
print(solution(arr, k))
