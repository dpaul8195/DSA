from collections import deque


class Solution:

    def reverse(self, s):
        s = s[::-1]
        res = []
        for ch in s:
            if ch == "(":
                res.append(")")
            elif ch == ")":
                res.append("(")
            else:
                res.append(ch)
        return res

    def order(self, ch):
        if ch == "+" or ch == "-":
            return 1
        if ch == "*" or ch == "/":
            return 2
        if ch == "^":
            return 3
        return -1

    def infixToPrefix(self, s):
        s = list(s)
        s = self.reverse(s)
        st = deque()
        res = []

        for ch in s:
            if ch.isalnum():
                res.append(ch)
            elif ch == "(":
                st.append(ch)
            elif ch == ")":
                while st and st[-1] != "(":
                    res.append(st.pop())
                st.pop()  # pop '('
            else:
                while (
                    st
                    and self.order(ch) < self.order(st[-1])
                    or (ch != "^" and st and self.order(ch) == self.order(st[-1]))
                ):
                    res.append(st.pop())
                st.append(ch)

        while st:
            res.append(st.pop())

        return "".join(res[::-1])
