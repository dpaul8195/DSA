from collections import deque


def prefixToInfixConversion(s: str) -> str:
    # Write your code here.
    st = deque()
    for i in range(len(s) - 1, -1, -1):
        if s[i].isalnum():
            st.append(s[i])
        else:
            t1 = st.pop()
            t2 = st.pop()
            temp = "(" + t1 + s[i] + t2 + ")"
            st.append(temp)

    return st.pop()
