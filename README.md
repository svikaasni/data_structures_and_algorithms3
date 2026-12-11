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
