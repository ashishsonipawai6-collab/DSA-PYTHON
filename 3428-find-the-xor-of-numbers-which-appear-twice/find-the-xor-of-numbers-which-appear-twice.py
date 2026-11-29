class Solution(object):
    def duplicateNumbersXOR(self, nums):

        seen = set()
        ans = 0

        for n in nums:
            if n in seen:
                ans ^= n
            seen.add(n)
        return ans