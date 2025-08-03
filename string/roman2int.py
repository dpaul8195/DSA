s = "MDCXCV"

d = {
    "I" : 1,
    "V" : 5,
    "X" : 10, 
    "L" : 50,
    "C" : 100,
    "D" : 500,
    "M" : 1000,
    "IV" : 4,
    "IX" : 9,
    "XL" : 40,
    "XC" : 90,
    "CD" : 400,
    "CM" : 900
}

n = len(s)
result = 0
i = 0
while i < n - 1:
    if(s[i] + s[i + 1] not in d):
        result += d[s[i]]
    else:
        result += d[s[i] + s[i + 1]]
        i += 1
    i += 1


if i == n - 1:
    result += d[s[n - 1]]


print(result)
