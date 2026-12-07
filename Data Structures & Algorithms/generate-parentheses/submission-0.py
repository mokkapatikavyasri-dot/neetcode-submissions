class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        stack = []

        def backtrack(open_n: int, closed_n: int):
            # Base case: valid combination of length 2 * n reached
            if open_n == closed_n == n:
                res.append("".join(stack))
                return

            # Choice 1: Add '(' if we haven't used all n opening parentheses
            if open_n < n:
                stack.append("(")
                backtrack(open_n + 1, closed_n)
                stack.pop()

            # Choice 2: Add ')' if it matches an unclosed '('
            if closed_n < open_n:
                stack.append(")")
                backtrack(open_n, closed_n + 1)
                stack.pop()

        backtrack(0, 0)
        return res