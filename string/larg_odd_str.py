num = "4206"
# import numpy as np

for i in range(len(num) - 1, -1, -1):
    if int(num[i]) % 2 == 0:
        continue
    print(num[:i + 1])
    break
print("")
