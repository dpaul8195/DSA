from collections import deque


def postToInfix(postfix: str) -> str:
    # Write your code here.
    st = deque()
    s = postfix
    for i in range(len(s)):
        if s[i].isalnum():
            st.append(s[i])
        else:
            t1 = st.pop()
            t2 = st.pop()
            temp = "(" + t2 + s[i] + t1 + ")"
            st.append(temp)

    return st.pop()
