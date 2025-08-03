def insert(ele):
    if not st or ele > st[-1]:
        st.append(ele)
        return
    top = st.pop()
    insert(ele)
    insert(top)

def solution(st):
    if not st:
        return
    top = st.pop()
    solution(st)
    insert(top)
    return st


st = [2, 1, 3]

print(solution(st))
