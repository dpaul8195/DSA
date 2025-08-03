def solution(mat):
    maxi = 0
    r = -1
    for i in range(len(mat)):
        count = 0
        for j in range(len(mat[0])):
            if(mat[i][j] == 1):
                count += 1
        
        if(count > maxi):
            maxi = count
            r = i
    
    return [r, maxi]

mat = [[0, 1], [1, 0]]

print(solution(mat))