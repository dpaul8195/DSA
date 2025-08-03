from collections import deque


class Solution:
    def isValid(self, s: str) -> bool:
        st = deque()
        n = len(s)
        for i in range(n):
            if s[i] in ["(", "{", "["]:
                st.append(s[i])
            else:
                if len(st) == 0:
                    return False
                top = st.pop()
                if s[i] == ")" and top == "(":
                    continue
                if s[i] == "}" and top == "{":
                    continue
                if s[i] == "]" and top == "[":
                    continue
                return False

        return len(st) == 0
