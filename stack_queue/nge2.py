from typing import List
from collections import deque


def nextGreaterElementII(a: List[int]) -> List[int]:
    # Write your code here.
    nums = a
    nge = [-1] * len(nums)
    st = deque()
    for i in range(2 * len(nums) - 1, -1, -1):
        while st and st[-1] <= nums[i % len(nums)]:
            st.pop()
        if i < len(nums):
            if not st:
                nge[i] = -1
            else:
                nge[i] = st[-1]
        st.append(nums[i % len(nums)])

    return nge
