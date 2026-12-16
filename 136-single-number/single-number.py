class Solution(object):
    def singleNumber(self, nums):
        ans = 0
        for val in nums:
            ans ^= val

        return ans