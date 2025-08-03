class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        i = 0
        j = 0
        n = len(nums)
        maxi = 0
        z = 0
        while i < n and j < n:
            if nums[j] == 1:
                j += 1
            else:
                if z < k:
                    j += 1
                    z += 1
                else:
                    maxi = max(maxi, j - i)
                    while nums[i] != 0:
                        i += 1
                    i += 1
                    z -= 1

        maxi = max(maxi, j - i)
        return maxi
