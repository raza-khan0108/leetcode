class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        answer = max(left)

        for i in range(n):
            a = left[i - 1] if i > 0 else 0
            b = right[i + 1] if i + 1 < n else 0

            if 0 < i < n - 1 and nums[i - 1] > nums[i + 1]:
                answer = max(answer, a + 1, b + 1)
            else:
                answer = max(answer, a + b + 1)

        return answer