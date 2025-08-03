# class Solution:
#     def maxScore(self, cardPoints: List[int], k: int) -> int:
#         def sol(nums, i, j, k):
#             if not k:
#                 return 0

#             tot1 = nums[i] + sol(nums, i + 1, j, k - 1)
#             tot2 = nums[j] + sol(nums, i, j - 1, k - 1)
#             return max(tot1, tot2)

#         return sol(cardPoints, 0, len(cardPoints) - 1, k)


class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        left_sum = 0
        right_sum = 0
        l = 0
        r = len(cardPoints) - 1
        total = 0
        while l < k:
            total += cardPoints[l]
            l += 1
        l -= 1
        maxi = total
        left_sum = total
        while l >= 0:
            left_sum -= cardPoints[l]
            l -= 1
            right_sum += cardPoints[r]
            r -= 1
            total = left_sum + right_sum
            maxi = max(total, maxi)

        return maxi
