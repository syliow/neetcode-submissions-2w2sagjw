class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        # pattern: dfs
        ROWS, COLS = len(heights), len(heights[0])

        def dfs(r, c, prev):
            res = 0  # effort

            # base case
            if (
                r < 0
                or r == ROWS
                or c < 0
                or c == COLS
                or heights[r][c] == "#"
                or abs(heights[r][c] - prev) > 1
            ):
                return 0 
            # base case: reach btm right
            if r == ROWS - 1 and c == COLS - 1:
                return res

            heights[r][c] = "#"
            # 4 directions
            res = 1 + max(
                dfs(r + 1, c, heights[r][c]),
                dfs(r - 1, c, heights[r][c]),
                dfs(r, c + 1, heights[r][c]),
                dfs(r, c - 1, heights[r][c]),
            )
            return res

        # go through whole grid
        for r in range(ROWS):
            for c in range(COLS):
                return dfs(r, c, float("-inf"))
