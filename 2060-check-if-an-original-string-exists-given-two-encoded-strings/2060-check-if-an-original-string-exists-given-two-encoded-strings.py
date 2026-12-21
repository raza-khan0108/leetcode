from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # Expand a number from s1.
            if diff <= 0 and i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                return False

            # Expand a number from s2.
            if diff >= 0 and j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                return False

            # Consume letters using unmatched wildcard positions.
            if diff > 0:
                return j < m and s2[j].isalpha() and dfs(i, j + 1, diff - 1)

            if diff < 0:
                return i < n and s1[i].isalpha() and dfs(i + 1, j, diff + 1)

            # Both sides must match literally.
            return (
                i < n and j < m
                and s1[i] == s2[j]
                and dfs(i + 1, j + 1, 0)
            )

        return dfs(0, 0, 0)