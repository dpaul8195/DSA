nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

total = 0
maxi = float("-inf")
for i in range(len(nums)):
    total += nums[i]
    if(total > maxi):
        maxi = total
    elif(total < 0):
        total = 0

print(maxi)
