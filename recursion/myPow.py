# def solution(x, n):
#     if n == 1:
#         return x
#     if n == 0:
#         return 1
#     if n > 0:
#         return x * solution(x, n- 1)
#     else:
#         n = - n
#         return 1/ (x * solution(x, n - 1))


def solution(x, n):
    if n== 1:
        return x
    half = solution(x, n//2)
    if n % 2 == 0:
        return half * half
    else:
        return half * half * x

x = 2.00000
n = 10

print(solution(x, n))