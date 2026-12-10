class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        positions = {value: i for i, value in enumerate(nums)}

        for old, new in operations:
            i = positions.pop(old)
            nums[i] = new
            positions[new] = i

        return nums