class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)

        expected_sum = n * (n + 1) // 2
        difference = expected_sum - total_sum

        return difference