s = "a good   example"

word = str()
result = str()
for i in s:
    if i == " ":
        if not len(word) == 0:
            if len(result) == 0:
                result = word + result
            else:
                result = word + " " + result
        word = str()
        continue
    word += i

if not len(word) == 0:
    if len(result) == 0:
        result = word + result
    else:
        result = word + " " + result
        
print(result)
