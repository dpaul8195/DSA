arr = [1, 2, 5, -7, 2, 6]

# total = 0
# maxi = float("-inf")
# for i in range(len(arr)):
#     total += arr[i]
#     maxi = max(maxi, total)
#     if(total < 0):
#         total = 0

# print(maxi)

arr = [569, -120, 576, 623, 545, 576, 361, 615, 437, 100, 840, 421, 484, 5, 525, 612, 154, 688, -805]
total = 0
maxi = float("-inf")
strat = 0
end = 0
temp = 0
for i in range(len(arr)):
    if(arr[i] < 0):
        total = 0
        temp = i + 1
        continue
    total += arr[i]
    if(total >= maxi):
        start = temp
        maxi = total
        end = i

    if(total < 0):
        total = 0


if(maxi < 0):
    print(-1)
    exit()
else:
    print(arr[start: end + 1])
