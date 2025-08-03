def solution(x):
    s = 1
    e = x
    ans = 0
    while(s <= e):
        m = s + (e - s) // 2
        if(m * m == x):
            return m
        elif(m * m > x):
            e = m - 1
        else:
            ans = m
            s = m + 1
    
    # if(m * m > x):
    #     return m - 1
    # else:
    #     return m

    return ans

x = 8
print(solution(x))