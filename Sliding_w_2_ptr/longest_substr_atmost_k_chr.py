def kDistinctChars(k, s: str):
    # Write your code here
    # Return an integer value
    l = 0
    r = 0
    d = dict()
    length = 0
    max_len = 0
    while r < len(s):
        if s[r] not in d:
            d[s[r]] = 1
        else:
            d[s[r]] += 1

        length += 1
        if len(d) <= k:
            max_len = max(length, max_len)
        else:
            while l < len(s) and len(d) > k:
                length -= 1
                d[s[l]] -= 1
                if d[s[l]] == 0:
                    del d[s[l]]
                l += 1
        r += 1

    max_len = max(length, max_len)

    return max_len
