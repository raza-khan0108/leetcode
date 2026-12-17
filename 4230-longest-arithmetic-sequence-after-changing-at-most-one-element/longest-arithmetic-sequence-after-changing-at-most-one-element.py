class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        diffs = [nums[i + 1] - nums[i] for i in range(n - 1)]
        m = len(diffs)

        left = [1] * m   # Equal-difference run ending at each index
        right = [1] * m  # Equal-difference run starting at each index

        for i in range(1, m):
            if diffs[i] == diffs[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(m - 2, -1, -1):
            if diffs[i] == diffs[i + 1]:
                right[i] = right[i + 1] + 1

        # Extend the longest existing arithmetic subarray by one element.
        answer = min(n, max(left) + 2)

        for i in range(1, n - 1):
            span = nums[i + 1] - nums[i - 1]
            if span % 2:
                continue

            d = span // 2
            left_len = left[i - 2] if i >= 2 and diffs[i - 2] == d else 0
            right_len = (
                right[i + 1]
                if i + 1 < m and diffs[i + 1] == d
                else 0
            )

            answer = max(answer, left_len + right_len + 3)

        return answer