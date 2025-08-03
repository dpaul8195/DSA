# Brute Forse

# matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]

# row = len(matrix)
# col = len(matrix[0])

# i = 0
# l = list()
# while i < row:
#     j = 0
#     while j < col:
#         if matrix[i][j] == 0:
#             l.append([i, j])

#         j += 1

#     i += 1

# for i, j in l:
#     k = 0
#     while(k < row):
#         matrix[k][j] = 0
#         k += 1
#     k = 0
#     while(k < col):
#         matrix[i][k] = 0
#         k += 1

# print(matrix)

# # Better
# matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]

# row = len(matrix)
# col = len(matrix[0])

# i = 0
# r = set()
# c = set()
# while i < row:
#     j = 0
#     while j < col:
#         if matrix[i][j] == 0:
#             r.add(i)
#             c.add(j)

#         j += 1

#     i += 1

# for i in r:
#     k = 0
#     while(k < col):
#         matrix[i][k] = 0
#         k += 1

# for j in c:
#     k = 0
#     while k < row:
#         matrix[k][j] = 0
#         k += 1


# print(matrix)

# optimal

matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
row = len(matrix)
col = len(matrix[0])

col0 = 1

for i in range(row):
    for j in range(col):
        if(matrix[i][j] == 0 and j != 0):
            matrix[0][j] = 0
            matrix[i][0] = 0
        elif(matrix[i][j] == 0 and j == 0):
            col0 = 0
            matrix[i][0] = 0

i = row - 1
while(i >= 0):
    j = col - 1
    while(j >= 0):
        if(j == 0):
            if(col0 == 0 or matrix[i][0] == 0):
                matrix[i][j] = 0
        elif(matrix[0][j] == 0 or matrix[i][0] == 0):
            matrix[i][j] = 0
        
        j -= 1
    
    i -= 1
print(matrix)
