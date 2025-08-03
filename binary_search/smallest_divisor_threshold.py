
# Brute Force
# def solution(nums, eps):
#     for i in range(1, max(nums)):
#         total = 0
#         for j in range(len(nums)):
#             total += f(nums[j], i)

#         print(total)
#         if total <= eps:
#             return i


# optimal
import math

def solution(nums, eps):
    s = 1
    e = max(nums)

    while(s < e):
        m = s + (e - s) // 2
        total = 0

        for i in range(len(nums)):
            total += math.ceil(nums[i]/ m)

        # print(total)
        if(total <= eps):
            e = m
        else:
            s = m + 1

    return s

nums = [44, 22, 33, 11, 1]
eps = 5
print(solution(nums, eps))

