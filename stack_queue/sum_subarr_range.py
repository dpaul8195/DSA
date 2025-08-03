from collections import deque


class Solution:

    def find_nse(self, nums):
        st = deque()
        nse = [-1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            ele = nums[i]
            while st and nums[st[-1]] >= ele:
                st.pop()
            if not st:
                nse[i] = len(nums)
            else:
                nse[i] = st[-1]

            st.append(i)

        return nse

    def find_psee(self, nums):
        st = deque()
        psee = [-1] * len(nums)
        for i in range(len(nums)):
            ele = nums[i]
            while st and nums[st[-1]] > ele:
                st.pop()

            if not st:
                psee[i] = -1
            else:
                psee[i] = st[-1]

            st.append(i)

        return psee

    def minimum(self, nums):
        total = 0
        nse = self.find_nse(nums)
        psee = self.find_psee(nums)
        for i in range(len(nums)):
            left = nse[i] - i
            right = i - psee[i]
            total += left * right * nums[i]

        return total

    def find_nge(self, nums):
        st = deque()
        nse = [-1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            ele = nums[i]
            while st and nums[st[-1]] <= ele:
                st.pop()
            if not st:
                nse[i] = len(nums)
            else:
                nse[i] = st[-1]

            st.append(i)

        return nse

    def find_pgee(self, nums):
        st = deque()
        psee = [-1] * len(nums)
        for i in range(len(nums)):
            ele = nums[i]
            while st and nums[st[-1]] < ele:
                st.pop()

            if not st:
                psee[i] = -1
            else:
                psee[i] = st[-1]

            st.append(i)

        return psee

    def maximum(self, nums):
        total = 0
        nge = self.find_nge(nums)
        pgee = self.find_pgee(nums)
        for i in range(len(nums)):
            left = nge[i] - i
            right = i - pgee[i]
            total += left * right * nums[i]

        return total

    def subArrayRanges(self, nums: List[int]) -> int:
        return self.maximum(nums) - self.minimum(nums)
