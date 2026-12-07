class Solution:
    def binary_search(self, left:int, right:int, nums:List[int], target:int) -> int:
        if left>right :
            return -1
        m=(left+right)//2
        if nums[m]==target:
            return m
        elif nums[m]<target:
            return self.binary_search(m+1, right, nums, target)
        else:
            return self.binary_search(0,m-1, nums, target)

    def search(self, nums: List[int], target: int) -> int:
        if len(nums)==1:
            return 0 if nums[0]==target else -1
        else:
            return self.binary_search(0, len(nums)-1, nums, target)
        
        