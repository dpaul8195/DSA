a = [1, 2, 3, 6, 4, 5]
flag = True
for i in range(1, len(a)):
    if a[i - 1] > a[i]:
        flag = False
    
print(flag)