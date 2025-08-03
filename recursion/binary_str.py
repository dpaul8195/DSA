def solution(s):
    if not s:
        return [""]
    rem = solution(s[1:])
    result = list()
    if s[0] == '?':
        for r in rem:
            result.append('0' + r)
            result.append('1' + r)
    else:
        for r in rem:
            result.append(s[0] + r)
    return result


s = '1?0'
print(solution(s))