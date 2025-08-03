def count_substrings_with_k_distinct(s: str, k: int) -> int:
    def at_most_k(s: str, k: int) -> int:
        count = {}
        left = 0
        total = 0

        for right in range(len(s)):
            char = s[right]
            count[char] = count.get(char, 0) + 1

            while len(count) > k:
                count[s[left]] -= 1
                if count[s[left]] == 0:
                    del count[s[left]]
                left += 1

            # All substrings ending at right and starting between left and right are valid
            total += right - left + 1

        return total

    return at_most_k(s, k) - at_most_k(s, k - 1)


print(count_substrings_with_k_distinct("abc", 2))  # Output: 2 → ["ab", "bc"]
print(count_substrings_with_k_distinct("aba", 2))  # Output: 3 → ["ab", "ba", "aba"]
print(count_substrings_with_k_distinct("aa", 1))  # Output: 3 → ["a", "a", "aa"]
