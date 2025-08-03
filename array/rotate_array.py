nums = [1,2,3,4,5]
k = 3

# def computeGCD(x, y):
#             while(y):
#                 x, y = y, x % y
#             return abs(x)

# gcd = computeGCD(len(nums), k)

# if (len(nums) / gcd) != 1:
#     j = 0
#     while j < gcd:
#         count = 0
#         i = j
#         ele = nums[j]
#         while count < len(nums) / gcd:
#             ele2 = nums[(i + k) % len(nums)]
#             nums[(i + k) % len(nums)] = ele
#             ele = ele2
#             i = (i + k) % len(nums)
#             count = count + 1
#         j = j + 1
# else:
#     ele = nums[0]
#     count = 0
#     i = 0
#     while count < len(nums):
#         ele2 = nums[(i + k) % len(nums)]
#         nums[(i + k) % len(nums)] = ele
#         ele = ele2
#         i = (i + k) % len(nums)
#         count = count + 1
                

# print(nums)

def rev(arr, n, m):
    start = n
    end = m - 1
    while start <= end:
        arr[start], arr[end] = arr[end], arr[start]
        start = start + 1
        end = end - 1
    
    return arr

rev(nums, 0, k)
rev(nums, k , len(nums))
rev(nums, 0, len(nums))
print(nums)