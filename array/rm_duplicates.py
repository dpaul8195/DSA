List = [0,0,1,1,1,2,2,3,3,4]
k = 1
for i in range(1, len(List)):
    if List[i - 1] == List[i]:
        continue
    List[k] = List[i]
    k = k + 1

print(k)
print(List)