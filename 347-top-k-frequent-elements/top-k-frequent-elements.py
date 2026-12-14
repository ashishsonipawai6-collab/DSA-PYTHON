class Solution(object):
    def topKFrequent(self, nums, k):
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        freq = [[] for i in range(len(nums) + 1)]
        for num, cnt in count.items():
            freq[cnt].append(num)
        res = []
        for i in range(len(nums), 0, -1):
            for num in freq[i]:
                res.append(num)

                if len(res) == k:
                    return res
        