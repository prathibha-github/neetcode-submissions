class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not board:
            return False
        if not word:
            return True
        nrows = len(board)
        ncols = len(board[0])
        visited = set()
        def search(row, col, index):
            if (row < 0 or row >= nrows) or (col < 0 or col >= ncols) or ((row, col) in visited) or (board[row][col] != word[index]):
                return False
            if index == len(word) - 1:
                return True
            visited.add((row, col))
            found = (
                search(row + 1, col, index + 1)
                or search(row, col + 1, index + 1)
                or search(row - 1, col, index + 1)
                or search(row, col - 1, index + 1)
            )
            visited.remove((row, col))
            return found
        
        for row in range(nrows):
            for col in range(ncols):
                if search(row, col, 0):
                    return True
        return False
                