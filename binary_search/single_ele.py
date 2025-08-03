nums = [1, 1, 2, 3, 3, 4, 4, 8, 8]

def solution(nums):
    s = 0
    e = len(nums) - 1

    while(s <= e):
        m = s + (e - s) // 2
        if(nums[m] == nums[m + 1] and m % 2 == 0):
            s = m + 2
        elif(nums[m - 1] == nums[m] and m % 2 != 0):
            s = m + 1
        elif(nums[m] == nums[m + 1] and m % 2 != 0):
            e = m - 1
        elif(nums[m - 1] == nums[m] and m % 2 == 0):
            e = m - 2
        else:
            return nums[m]

print(solution(nums))


# class Solution:
#     def singleNonDuplicate(self, nums: List[int]) -> int:
#         s = 0
#         e = len(nums) - 1

#         while s < e:
#             mid = s + (e - s) // 2

#             # Ensure mid is even so we always compare pairs (mid, mid+1)
#             if mid % 2 == 1:
#                 mid -= 1

#             if nums[mid] == nums[mid + 1]:
#                 # Unique is in right half
#                 s = mid + 2
#             else:
#                 # Unique is in left half (could be at mid)
#                 e = mid

#         return nums[s]
