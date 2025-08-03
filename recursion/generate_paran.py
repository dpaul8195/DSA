class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = list()

        def backtrack(curr, open, close):
            if len(curr) == 2 * n:
                result.append(curr)
                return

            if open < n:
                backtrack(curr + "(", open + 1, close)

            if open > close:
                backtrack(curr + ")", open, close + 1)

        backtrack("", 0, 0)
        return result
