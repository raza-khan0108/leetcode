class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        limit = 10**5

        # Put the replacement value in the triple, choosing the two
        # original values with the largest absolute values.
        abs_values = sorted((abs(x) for x in nums), reverse=True)
        best = limit * abs_values[0] * abs_values[1]

        # If there are at least four elements, replace one outside the
        # triple and keep the best original triple unchanged.
        if len(nums) >= 4:
            values = sorted(nums)
            best = max(
                best,
                values[-1] * values[-2] * values[-3],
                values[0] * values[1] * values[-1],
            )

        return best