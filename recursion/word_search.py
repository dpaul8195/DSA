from typing import List
def exist(board: List[List[str]], word: str) -> bool:
    n = len(board)
    m = len(board[0])

    def search(i, j, idx):
        if idx == len(word):
            return True
        if i < 0 or j < 0 or i > n - 1 or j > m - 1:
            return False

        if board[i][j] != word[idx]:
            return False

        temp = board[i][j]
        board[i][j] = "#"
        res = (
            search(i + 1, j, idx + 1)
            or search(i, j + 1, idx + 1)
            or search(i - 1, j, idx + 1)
            or search(i, j - 1, idx + 1)
        )
        board[i][j] = temp
        return res

    for i in range(n):
        for j in range(m):
            if board[i][j] == word[0]:
                if search(i, j, 0):
                    return True

    return False


print(exist([['a', 'b'], ['c', 'd']], "abd"))