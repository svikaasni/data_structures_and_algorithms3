# LeetCode 3983 – Subsequence After One Replacement

## Problem Description
Given two strings `s` and `t`, determine whether `s` can be made a subsequence of `t` by replacing at most one character in `s` with any lowercase English letter.

Return `True` if it is possible; otherwise, return `False`.

## Approach: Two Pointers + Greedy

The solution uses two pointers to track matching progress:

- `without`: Tracks the number of characters matched without replacement.
- `with_change`: Tracks the number of characters matched when one replacement is allowed.

### Algorithm
1. Initialize both pointers to `0`.
2. Traverse string `t` character by character.
3. Match the current character with the next required character in `s`.
4. Update the replacement state using `max(with_change, without + 1)`.
5. If all characters of `s` are matched, return `True`.
6. Otherwise, return `False`.

## Python Solution

```python
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        without = 0
        with_change = 0

        for ch in t:
            if with_change < n and s[with_change] == ch:
                with_change += 1

            with_change = max(with_change, without + 1)

            if without < n and s[without] == ch:
                without += 1

            if with_change == n:
                return True

        return False
```

## Complexity Analysis

- **Time Complexity:** O(n + m), where n and m are the lengths of strings `s` and `t`.
- **Space Complexity:** O(1), as only a constant number of variables are used.

## Key Concepts
- Two Pointers
- Greedy Algorithm
- String Manipulation
- Subsequence Matching

## Learning Outcome
This problem demonstrates how greedy techniques and pointer-based state tracking can optimize string matching problems without requiring additional data structures.

## LeetCode
[3983 – Subsequence After One Replacement](https://leetcode.com/problems/subsequence-after-one-replacement/)


---


LeetCode 3738 – Longest Non-Decreasing Subarray After Replacing at Most One Element

Problem

Given an integer array "nums", find the maximum length of a contiguous non-decreasing subarray after replacing at most one element with any integer.

A subarray is non-decreasing if:

"nums[i] >= nums[i - 1]"

Approach: Prefix and Suffix Dynamic Programming

Use two auxiliary arrays:

- "left[i]": Length of the longest non-decreasing subarray ending at index "i".
- "right[i]": Length of the longest non-decreasing subarray starting at index "i".

Algorithm

1. Initialize both arrays with "1".
2. Traverse from left to right to calculate prefix lengths.
3. Traverse from right to left to calculate suffix lengths.
4. Consider replacing each element.
5. Check whether the elements on both sides can be connected.
6. Update the maximum possible subarray length.
7. Return the maximum length.

Python 3 Solution

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            a = left[i - 1] if i > 0 else 0
            b = right[i + 1] if i < n - 1 else 0

            if i > 0 and i < n - 1 and nums[i - 1] > nums[i + 1]:
                ans = max(ans, a + 1, b + 1)
            else:
                ans = max(ans, a + b + 1)

        return ans

Complexity Analysis

Complexity| Value
Time Complexity| O(n)
Space Complexity| O(n)

- Time: Two DP traversals and one replacement evaluation traversal.
- Space: Two auxiliary arrays of size "n".

Key Concepts

- Dynamic Programming
- Prefix and Suffix Arrays
- Non-Decreasing Subarrays
- Array Traversal
- Boundary Condition Handling

Key Takeaway

Precomputing non-decreasing subarray lengths from both directions allows us to efficiently evaluate the effect of replacing each element without repeatedly traversing the array.

Time Complexity: O(n)
Space Complexity: O(n)


---

LeetCode 3872 – Longest Arithmetic Sequence After Changing At Most One Element

Problem Statement

Given an integer array "nums", find the maximum length of a contiguous arithmetic subarray after changing at most one element.

An arithmetic subarray is a contiguous sequence in which the difference between every pair of consecutive elements is constant.

Approach: Dynamic Programming

Use two arrays to track arithmetic subarray lengths:

- "left[i]": Length of the longest arithmetic subarray ending at index "i".
- "right[i]": Length of the longest arithmetic subarray starting at index "i".

Algorithm

1. Calculate the longest arithmetic subarray ending at each index.
2. Calculate the longest arithmetic subarray starting at each index.
3. Iterate through each middle element as the possible element to replace.
4. Check whether the left and right sequences can be extended or joined.
5. If the difference between the neighboring elements is divisible by 2, calculate the required replacement value.
6. Update the maximum length.

Python Solution

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] + [2] * (n - 1)

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        right = [2] * (n - 1) + [1]

        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left[n - 2], right[1]) + 1

        for i in range(1, n - 1):
            diff, rem = divmod(
                nums[i + 1] - nums[i - 1], 2
            )

            curr = max(left[i - 1], right[i + 1]) + 1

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

Complexity Analysis

Complexity| Value
Time Complexity| O(n)
Space Complexity| O(n)

- Time: Two preprocessing passes and one iteration over the array.
- Space: Two auxiliary arrays of size "n".

Key Concepts

- Dynamic Programming
- Array Traversal
- Arithmetic Sequences
- Prefix and Suffix Processing
- Optimization

Example

Input:

nums = [9, 7, 5, 10, 1]

Modification:

Replace 10 with 3

Output:

5

Explanation:
The modified array becomes "[9, 7, 5, 3, 1]", which forms an arithmetic sequence with a common difference of "-2".

Difficulty

Medium

Platform

LeetCode – Problem 3872
