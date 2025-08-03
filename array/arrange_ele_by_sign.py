# nums = [3, 1, -2, -5, 2, -4]

# result = list()
# n = len(nums)
# i = 0
# while(nums[i] < 0):
#     i += 1

# j = 0
# while(nums[j] > 0):
#     j += 1

# for idx in range(n):
#     if(idx % 2 == 0):
#         result.append(nums[i])
#         i += 1
#         while(i < n and nums[i] < 0):
#             i += 1
#     else:
#         result.append(nums[j])
#         j += 1
#         while(j < n and nums[j] > 0):
#             j += 1

# print(result)


nums = [3, 1, -2, -5, 2, -4]

result = [0] * len(nums)
n = len(nums)
pos = 0
neg = 1

for i in range(n):
    if(nums[i] > 0):
        result[pos] = nums[i]
        pos = pos + 2
    else:
        result[neg] = nums[i]
        neg = neg + 2

print(result)
