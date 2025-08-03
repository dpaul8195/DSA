from collections import deque


def order(s):
    if s == "+" or s == "-":
        return 1
    if s == "*" or s == "/":
        return 2
    if s == "^":
        return 3
    return -1


def infixToPostfix(exp: str) -> str:
    # Write your code here.
    res = ""
    st = deque()
    for i in range(len(exp)):
        ch = exp[i]
        if ch.isalnum():
            res += ch
        elif not st:
            st.append(ch)
        elif ch == "(":
            st.append(ch)
        elif ch == ")":
            while st and st[-1] != "(":
                res += st.pop()
            st.pop()
        else:

            if order(ch) > order(st[-1]):
                st.append(ch)
                continue
            while st and order(ch) <= order(st[-1]) and ch != "(":
                res += st.pop()

            st.append(ch)

    while st:
        res += st.pop()

    return res
