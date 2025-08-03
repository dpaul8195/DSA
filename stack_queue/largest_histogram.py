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

    def largestRectangleArea(self, heights: List[int]) -> int:
        # nse = self.find_nse(heights)
        # psee = self.find_psee(heights)
        # maxi = 0
        # for i in range(len(heights)):
        #     left = nse[i] - i
        #     right = i - psee[i]
        #     total = left + right - 1
        #     maxi = max(maxi, total * heights[i])

        # return maxi

        maxi = 0
        st = deque()
        for i in range(len(heights)):
            while st and heights[st[-1]] > heights[i]:
                ele = st.pop()
                nse = i
                if not st:
                    pse = -1
                else:
                    pse = st[-1]
                maxi = max(maxi, (nse - pse - 1) * heights[ele])
            st.append(i)

        while st:
            ele = st.pop()
            nse = len(heights)
            if not st:
                pse = -1
            else:
                pse = st[-1]
            maxi = max(maxi, (nse - pse - 1) * heights[ele])

        return maxi
