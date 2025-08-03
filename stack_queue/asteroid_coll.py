from collections import deque


class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st = deque()
        for i in range(len(asteroids)):
            flag = True
            ele = asteroids[i]
            while st and st[-1] > 0 and ele < 0:
                if abs(st[-1]) < abs(ele):
                    st.pop()
                elif abs(st[-1]) == abs(ele):
                    st.pop()
                    flag = False
                    break
                else:
                    flag = False
                    break
            if flag:
                st.append(ele)

        return list(st)
