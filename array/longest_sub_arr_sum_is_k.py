# a = [
#     0,
#     2,
#     5,
#     3,
#     3,
#     4,
#     4,
#     3,
#     0,
#     5,
#     5,
#     4,
#     4,
#     4,
#     3,
#     2,
#     0,
#     2,
#     3,
#     1,
#     3,
#     0,
#     4,
#     3,
#     1,
#     4,
#     5,
#     2,
#     4,
#     3,
#     1,
#     4,
#     5,
#     0,
#     3,
#     4,
#     0,
# ]
# k = 52

# For positive and negative
# d =dict()

# i = 0
# n = len(a)
# pre_sum = 0
# maxi = 0
# while(i < n):
#     pre_sum += a[i]
#     if pre_sum not in d:
#         d[pre_sum] = i
#     if(pre_sum == k):
#         maxi = max(maxi, i + 1)

#     if(pre_sum > k):
#         if(pre_sum - k in d):
#             maxi = max(maxi, i - d[pre_sum - k])

#     i += 1

# print(maxi)

nums = [1, 2, 3, 1, 1, 1, 1]
k = 3

j = 0
i = 0
total = 0
result = -1

while i >= j and i < len(nums):
    total += nums[i]
    i += 1
    while total > k:
        total -= nums[j]
        j += 1
    if total == k:
        result = max(result, i - j)

print(result)
