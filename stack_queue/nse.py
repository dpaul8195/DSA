from collections import deque


def nextSmallerElement(arr, n):
    # Write your code here.
    st = deque()
    nse = [-1] * n
    for i in range(n - 1, -1, -1):
        ele = arr[i % n]
        while st and st[-1] >= ele:
            st.pop()
        if i < n:
            if not st:
                nse[i] = -1
            else:
                nse[i] = st[-1]

        st.append(ele)

    return nse
