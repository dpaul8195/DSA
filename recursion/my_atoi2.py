# from typing import Optional


# def solution(s):
#     if len(s) == 0:
#         return ""

#     if s[0].isdigit():
#         return s[0] + solution(s[1:])

#     else:
#         return ""


# def createAtoi(s: str) -> int:
#     # write your code here
#     INT_MIN, INT_MAX = -(2**31), 2**31 - 1
#     s = s.strip()
#     if s[0] in ["+", "-"]:
#         sign = s[0]
#         result = solution(s[1:])
#         if len(result) == 0:
#             return 0
#         else:
#             result = int(s[0] + result)
#             if result > INT_MAX:
#                 return INT_MAX
#             if result < INT_MIN:
#                 return INT_MIN
#             else:
#                 return result
#     else:
#         result = solution(s)
#         if len(result) == 0:
#             return 0
#         else:
#             result = int(solution(s))

#         if result > INT_MAX:
#             return INT_MAX
#         if result < INT_MIN:
#             return INT_MIN
#         else:
#             return result


from typing import Optional


def solution(s):
    if len(s) == 0:
        return ""

    if s[0].isdigit():
        return s[0] + solution(s[1:])

    else:
        return ""


def createAtoi(s: str) -> int:
    # write your code here
    INT_MIN, INT_MAX = -(2**31), 2**31 - 1
    s = s.strip()
    start = 0
    sign = 1
    if s[0] == "+" or s[0] == "-":
        sign = -1 if s[0] == "-" else 1
        start = 1

    result = solution(s[start:])
    if len(result) == 0:
        return 0
    else:
        result = sign * int(result)

    if result > INT_MAX:
        return INT_MAX
    if result < INT_MIN:
        return INT_MIN
    else:
        return result
