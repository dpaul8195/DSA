n = 3
m = 27

def solution(n, m):
    s = 0
    e = m

    while(s <= e):
        mid = s + (e - s) // 2

        if(mid ** n == m):
            return mid
        elif(mid ** n > m):
            e = mid - 1
        else:
            s = mid + 1
        
    return -1

print(solution(n, m))