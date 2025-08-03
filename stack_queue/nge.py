from collections import deque


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        st = deque()
        nge = dict()
        for i in range(len(nums2) - 1, -1, -1):
            ele = nums2[i]
            while st and st[-1] < ele:
                st.pop()
            if not len(st):
                nge[ele] = -1
                st.append(ele)
            elif ele < st[-1]:
                nge[ele] = st[-1]
                st.append(ele)
        res = [-1] * len(nums1)
        for i in range(len(nums1)):
            res[i] = nge[nums1[i]]

        return res
