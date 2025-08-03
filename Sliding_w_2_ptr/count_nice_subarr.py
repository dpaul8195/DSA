class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        def less_num(k):
            l = 0
            r = 0
            n = len(nums)
            total = 0
            count = 0
            while r < n:
                if nums[r] % 2 != 0:
                    total += 1
                while l < n and total > k:
                    if nums[l] % 2 != 0:
                        total -= 1
                    l += 1
                count += r - l + 1
                r += 1

            return count

        return less_num(k) - less_num(k - 1)
