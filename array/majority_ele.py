nums = [2, 2, 1, 1, 1, 2, 2]

# d = dict()
# n = len(nums)
# for i, ele in enumerate(nums):
#     if ele in d:
#         d[ele] = d[ele] + 1
#         if(d[ele] > n // 2):
#             print(ele)
#     else:
#         d[ele] = 1



# nums.sort()
# count = 1
# n = len(nums)
# for i in range(n - 1):
#     if(nums[i] == nums[i + 1]):
#         count += 1
#         if(count > n // 2):
#             print(nums[i])
#     else:
#         count = 1


# morer's algo
count = 0
same = nums[0]
for i, ele in enumerate(nums):
    if(ele == same):
        count +=1
    else:
        count -=1
    if(count == 0):
        same = ele

print(same)