from collections import deque


def postfixToPrefix(s: str) -> str:
    # Write your code here.
    st = deque()
    for i in range(len(s)):
        if s[i].isalnum():
            st.append(s[i])
        else:
            t1 = st.pop()
            t2 = st.pop()
            temp = s[i] + t2 + t1
            st.append(temp)

    return st.pop()
