from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_subarray_extremes(is_max: bool) -> int:
            stack = []
            left = [0] * n
            right = [0] * n

            for i in range(n):
                while stack and (
                    nums[stack[-1]] < nums[i] if is_max else nums[stack[-1]] > nums[i]
                ):
                    stack.pop()
                left[i] = i - stack[-1] if stack else i + 1
                stack.append(i)

            stack.clear()

            for i in range(n - 1, -1, -1):
                while stack and (
                    nums[stack[-1]] <= nums[i] if is_max else nums[stack[-1]] >= nums[i]
                ):
                    stack.pop()
                right[i] = stack[-1] - i if stack else n - i
                stack.append(i)

            return sum(nums[i] * left[i] * right[i] for i in range(n))

        return sum_subarray_extremes(True) - sum_subarray_extremes(False)
