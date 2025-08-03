from collections import deque


class Solution:

    def find_nse(self, arr):
        st = deque()
        nse = [-1] * len(arr)
        for i in range(len(arr) - 1, -1, -1):
            ele = arr[i]
            while st and arr[st[-1]] >= ele:
                st.pop()

            if not st:
                nse[i] = len(arr)
            else:
                nse[i] = st[-1]

            st.append(i)

        return nse

    def find_psee(self, arr):
        st = deque()
        psee = [-1] * len(arr)
        for i in range(len(arr)):
            ele = arr[i]
            while st and arr[st[-1]] > ele:
                st.pop()

            if not st:
                psee[i] = -1
            else:
                psee[i] = st[-1]

            st.append(i)

        return psee

    def sumSubarrayMins(self, arr: List[int]) -> int:
        nse = self.find_nse(arr)
        psee = self.find_psee(arr)
        mod = 10**9 + 7
        total = 0

        for i in range(len(arr)):
            left = nse[i] - i
            right = i - psee[i]

            total = (total + (arr[i] * left * right) % mod) % mod

        return int(total)
