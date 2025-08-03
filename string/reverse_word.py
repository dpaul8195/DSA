s = "the sky is blue"

key = ""
res = ""
for i in range(len(s)):
    if s[i] == " " and key == "":
        continue
    if s[i] == " ":
        if key != "":
            res = key + " " + res
        else:
            res = key + res
        key = ""
    else:
        key += s[i]

if key != "":
    res = key + " " + res
else:
    res = key + res

print(res)