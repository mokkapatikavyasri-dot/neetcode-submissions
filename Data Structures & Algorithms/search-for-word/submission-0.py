class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int, i: int) -> bool:
            # All characters in word have been matched
            if i == len(word):
                return True
            
            # Out of bounds or character mismatch
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[i]:
                return False
            
            # Temporarily mark the current cell as visited
            temp = board[r][c]
            board[r][c] = "#"
            
            # Explore all 4 adjacent directions
            found = (
                dfs(r + 1, c, i + 1) or
                dfs(r - 1, c, i + 1) or
                dfs(r, c + 1, i + 1) or
                dfs(r, c - 1, i + 1)
            )
            
            # Backtrack: restore the original character
            board[r][c] = temp
            return found

        # Try starting the word from every cell in the grid
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
                    
        return False