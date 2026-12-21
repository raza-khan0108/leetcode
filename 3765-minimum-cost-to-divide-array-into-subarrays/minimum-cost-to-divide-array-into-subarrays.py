from itertools import accumulate

class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pre_nums = list(accumulate(nums, initial=0))
        pre_cost = list(accumulate(cost, initial=0))
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            dp[i] = float("inf")

            for j in range(i + 1, n + 1):
                current = (pre_nums[j] + k) * (pre_cost[j] - pre_cost[i])
                remaining = dp[j] + k * (pre_cost[n] - pre_cost[j])

                dp[i] = min(dp[i], current + remaining)

        return dp[0]