class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)
        # Step 1: Precompute palindrome substrings using DP
        dp = [[False] * n for _ in range(n)]
        
        for end in range(n):
            for start in range(end + 1):
                if s[start] == s[end] and (end - start <= 2 or dp[start + 1][end - 1]):
                    dp[start][end] = True
                    
        result = []
        path = []
        
        # Step 2: Backtrack to find all valid partitions
        def backtrack(start: int):
            if start == n:
                result.append(path[:])
                return
            
            for end in range(start, n):
                if dp[start][end]:
                    path.append(s[start : end + 1])
                    backtrack(end + 1)
                    path.pop()  # Undo choice to explore other splits
                    
        backtrack(0)
        return result