# def solution(n):
#     if n == 1:
#         return 5
#     if n == 2:
#         return 20
#     half = n // 2
#     if n % 2 == 0:
#         return (20**half) % (10**9 + 7)
#     else:
#         return (20**half * 5) % (10**9 + 7)


def myexp(x, n):
    if n == 1:
        return x
    half = myexp(n // 2)
    if n % 2 == 0:
        return half * half
    else:
        return half * half * x

def solution(n):
    even = n // 2 + 1
    odd = n // 2
    return (myexp(5, even) * myexp(4, odd)) % (10**9 + 7)

n = 6

print(solution(n))
