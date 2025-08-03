nums = [1, 1, 0, 1, 1, 1]
count = 0
maxi = 0
for i in nums:
    if i == 1:
        count = count + 1
    if i == 0:
        maxi = max(maxi, count)
        count = 0

maxi = max(maxi, count)
print(maxi)
