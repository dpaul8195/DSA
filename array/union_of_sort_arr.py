a = [1, 2, 3, 3]
b = [2, 2, 4]
result = list()

i, j = 0, 0
while(i < len(a) and j < len(b)):
    if(a[i] < b[j]):
        result.append(a[i])
        i = i + 1
        
    elif a[i] > b[j]:
        result.append(b[j])
        j = j + 1
        
    else:
        result.append(a[i])
        i = i + 1
        j = j + 1

    while i < len(a) and a[i] == a[i - 1]:
        i = i + 1
    while j < len(b) and b[j] == b[j - 1]:
        j = j + 1

while(i < len(a)):
    result.append(a[i])
    i = i + 1
    while i < len(a) and a[i] == a[i - 1]:
        i = i + 1

while j < len(b):
    result.append(b[j])
    j = j + 1
    while j < len(b) and b[j] == b[j - 1]:
        j = j + 1


print(result)
