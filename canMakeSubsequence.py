
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        without = 0
        with_change = 0

        for ch in t:

            # Match using the current replacement state
            if with_change < n and s[with_change] == ch:
                with_change += 1

            # Reserve one position for replacement
            with_change = max(with_change, without + 1)

            # Match without replacement
            if without < n and s[without] == ch:
                without += 1

            if with_change == n:
                return True

        return False
