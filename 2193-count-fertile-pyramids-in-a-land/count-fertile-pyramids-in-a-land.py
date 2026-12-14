class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(reverse_rows: bool) -> int:
            total = 0
            prev = [0] * n
            rows = range(m) if reverse_rows else range(m - 1, -1, -1)

            for r in rows:
                curr = [0] * n
                for c in range(n):
                    if grid[r][c] == 0:
                        continue

                    height = 1
                    if 0 < c < n - 1:
                        height += min(prev[c - 1], prev[c], prev[c + 1])

                    curr[c] = height
                    total += height - 1

                prev = curr

            return total

        return count(False) + count(True)