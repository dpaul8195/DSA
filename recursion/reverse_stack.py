def insert(ele):
    if not st:
        st.append(ele)
        return
    top = st.pop()
    insert(ele)
    st.append(top)

def solution(st: list):
    if not st:
        return
    top = st.pop()
    solution(st)
    insert(top)

st = [1, 2, 3, 4, 5]
solution(st)
print(st)
