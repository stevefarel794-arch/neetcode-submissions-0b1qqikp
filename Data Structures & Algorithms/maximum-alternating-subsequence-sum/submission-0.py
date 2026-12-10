class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        
        if nums[0] >= nums[1]:
            isIncreasing = False
            s = nums[0]
        else:
            isIncreasing = True
            s = 0
            
        i = 1
        while i != n - 1:
            if isIncreasing and nums[i] <= nums[i + 1]:
                i += 1
            elif isIncreasing and nums[i] > nums[i + 1]:
                s += nums[i]
                isIncreasing = False
                i += 1
            elif not isIncreasing and nums[i] >= nums[i + 1]:
                i += 1
            else:
                s -= nums[i]
                isIncreasing = True
                i += 1
                
        
        return s + nums[n - 1] if isIncreasing else s
