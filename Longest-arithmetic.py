
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        # Left: longest arithmetic subarray ending at i
        left = [1] + [2] * (n - 1)

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # Right: longest arithmetic subarray starting at i
        right = [2] * (n - 1) + [1]

        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Change the first or last element
        ans = max(left[n - 2], right[1]) + 1

        # Try changing each middle element
        for i in range(1, n - 1):

            diff, rem = divmod(nums[i + 1] - nums[i - 1], 2)

            # Extend either the left or right sequence
            curr = max(left[i - 1], right[i + 1]) + 1

            # Try joining both sides
            if rem == 0:

                a = 1
                b = 1

                if i > 1 and nums[i - 1] - nums[i - 2] == diff:
                    a = left[i - 1]

                if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                    b = right[i + 1]

                curr = max(curr, a + b + 1)

            ans = max(ans, curr)

        return ans
