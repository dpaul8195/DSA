class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        d = dict()
        l = 0
        r = 0
        n = len(fruits)
        maxi = 0
        total = 0
        while l < n and r < n:
            if len(d) <= 2:
                if fruits[r] not in d:
                    d[fruits[r]] = 1
                else:
                    d[fruits[r]] += 1

                total += 1

                r += 1
            else:
                d[fruits[l]] -= 1
                total -= 1
                maxi = max(maxi, total)
                if d[fruits[l]] == 0:
                    del d[fruits[l]]
                l += 1

        if len(d) > 2:
            total -= 1
        maxi = max(maxi, total)
        return maxi
