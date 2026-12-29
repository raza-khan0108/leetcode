class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        pre = [0] * n

        for u, v in edges:
            pre[v] |= 1 << u

        total = 1 << n
        dp = [-1] * total
        dp[0] = 0

        for mask in range(total):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1
            remaining = (total - 1) ^ mask

            while remaining:
                bit = remaining & -remaining
                i = bit.bit_length() - 1
                remaining ^= bit

                if (pre[i] & mask) == pre[i]:
                    new_mask = mask | bit
                    dp[new_mask] = max(
                        dp[new_mask],
                        dp[mask] + pos * score[i]
                    )

        return dp[total - 1]