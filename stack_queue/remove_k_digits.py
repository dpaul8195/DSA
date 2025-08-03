from collections import deque


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if k == len(num):
            return "0"
        st = deque()
        for i in range(len(num)):
            while st and k and st[-1] > num[i]:
                st.pop()
                k -= 1

            st.append(num[i])

        while k:
            st.pop()
            k -= 1

        while st and st[0] == "0":
            st.popleft()

        if not st:
            return "0"
        res = "".join(st)

        return res
