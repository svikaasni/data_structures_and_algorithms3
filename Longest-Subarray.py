
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        # Store input midway
        serathion = nums[:]

        left = [1] * n
        right = [1] * n

        # Calculate non-decreasing prefix lengths
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Calculate non-decreasing suffix lengths
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        # Try replacing every element
        for i in range(n):
            a = left[i - 1] if i > 0 else 0
            b = right[i + 1] if i < n - 1 else 0

            if i > 0 and i < n - 1 and nums[i - 1] > nums[i + 1]:
                ans = max(ans, a + 1, b + 1)
            else:
                ans = max(ans, a + b + 1)

        return ans
