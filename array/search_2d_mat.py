# Not Solved
matrix = [[1], [3]]
target = 3

start = 0
end = len(matrix) - 1

j = 0

while(start <= end):
    i = start + (end - start) //2
    if(start == end):
        break
    if(matrix[i][j] == target):
        print([i, j])
        break
    elif(matrix[i][j] < target and start != i):
        start = i
    else:
        end = i - 1

start = 0
end = len(matrix[0]) - 1

while start <= end:
    j = start + (end - start) // 2
    if matrix[i][j] == target:
        print([i, j])
        break
    elif matrix[i][j] < target:
        start = j + 1
    else:
        end = j - 1
