class Solution(object):
    def searchRange(self, nums, target):

        def lowerBound(nums, target):
            n = len(nums)
            lb = -1
            low = 0
            high = n-1
            while low <= high:
                mid = (low+high) // 2
                if nums[mid] >= target:
                    lb = mid
                    high = mid - 1
                else:
                    low = mid + 1
            return lb

        def upperBound(nums, target):
            n = len(nums)
            ub = -1
            low = 0
            high = n-1
            while low <= high:
                mid = (low+high) // 2
                if nums[mid] > target:
                    ub = mid
                    high = mid - 1
                else:
                    low = mid + 1
            return ub

        lb = lowerBound(nums, target)
        if lb == -1 or nums[lb] != target: 
            return [-1, -1]
        ub = upperBound(nums, target)
        if ub == -1:
            ub = len(nums)
        return [lb, ub-1]
        