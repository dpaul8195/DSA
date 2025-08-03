class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        def less_sum(nums, goal):
            if goal < 0:
                return 0
            l = 0
            r = 0
            n = len(nums)
            count = 0
            total = 0
            while r < n:
                total += nums[r]
                while l < n and total > goal:
                    total -= nums[l]
                    l += 1

                count += r - l + 1
                r += 1

            return count

        return less_sum(nums, goal) - less_sum(nums, goal - 1)
