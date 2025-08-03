matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

n = len(matrix)

def T(matrix):
    i = 0
    n = len(matrix)
    while(i < n):
        j = i
        while(j < n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
            j += 1
        i += 1
    

T(matrix)

for i in range(n):
    matrix[i].reverse()

print(matrix)