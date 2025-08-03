# def solution(matrix, target):
#     s = 0
#     e = len(matrix) - 1
#     n = len(matrix[0]) - 1

#     for _ in range(10):
#         if(s + 1) == e:
#             s = e
#         m = s + (e - s) // 2
#         if(matrix[m][0] == target or matrix[m][n] == target):
#             return True
#         elif(matrix[m][0] > target):
#             e = m - 1
#         else:
#             s = m
    
#     m = s
#     ss = 0
#     ee = len(matrix[m]) - 1

#     while(ss <= ee):
#         mm = ss + (ee - ss) // 2
#         if(matrix[m][mm] == target):
#             return True
#         elif(matrix[m][mm] > target):
#             ee = mm - 1
#         else:
#             ss = mm + 1
    
#     return False

def solution(matrix, target):
    n = len(matrix)
    m = len(matrix[0])
    s = 0
    e = m * n - 1

    while(s <= e):
        mid = s + (e - s) // 2
        
        r = int(mid / m)
        c = int(mid % m)

        if(matrix[r][c] == target):
            return True
        elif(matrix[r][c] > target):
            e = mid - 1
        else:
            s = mid + 1
    
    return False

matrix = [[1]]

target = 0

print(solution(matrix, target))
