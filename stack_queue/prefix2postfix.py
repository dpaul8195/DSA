from typing import List
from collections import deque


def preToPost(s: str) -> str:
    st = deque()
    for i in range(len(s) - 1, -1, -1):
        if s[i].isalnum():
            st.append(s[i])
        else:
            t1 = st.pop()
            t2 = st.pop()
            temp = t1 + t2 + s[i]
            st.append(temp)

    return st.pop()
