nums = [100, 4, 200, 1, 3, 2]

s = set(nums)

result = 0
for i in s:
    count = 0
    if(i - 1 in s):
        continue

    else:
        count += 1
        while(i + 1 in s):
            count += 1
            i += 1

        result = max(count, result)
print(result)
