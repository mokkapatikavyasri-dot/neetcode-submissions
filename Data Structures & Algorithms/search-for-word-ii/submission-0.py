class Solution(object):
    def findWords(self, board, words):
        trie = {}
        for word in words:
            node = trie
            for ch in word:
                node = node.setdefault(ch, {})
            node["$"] = word

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(r, c, parent):
            ch = board[r][c]

            if ch not in parent:
                return

            node = parent[ch]
            if "$" in node:
                result.append(node.pop("$"))
            board[r][c] = "#"
            for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != "#" and
                    board[nr][nc] in node):
                    dfs(nr, nc, node)

            board[r][c] = ch

            if not node:
                del parent[ch]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in trie:
                    dfs(r, c, trie)

        return result