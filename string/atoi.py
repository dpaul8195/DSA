s = "-+12"


def myAtoi(s: str) -> int:
    i = 0
    n = len(s)
    if n == 0:
        return 0
    while i < n and s[i] == " ":
        i += 1

    if n == i:
        return 0

    j = i
    if s[i] == "-" or s[i] == "+":
        if s[i] == "+":
            j += 1
        i += 1

    while i < n:
        if s[i].isdigit():
            i += 1
        else:
            break
    if i != j and (s[j:i] != "-"):
        result = int(s[j:i])
    else:
        return 0

    if result > 2**31 - 1:
        result = 2**31 - 1
    if result < -(2**31):
        result = -(2**31)

    return result

print(myAtoi(s))