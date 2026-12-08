class Solution:
    def binary_search(self, left:int, nums:List[int], right:int):
        if left==right:
            return left
        elif nums[left]<nums[right]:
            return left
        else:
            m=((left+right)//2) +1
            if nums[m-1]>nums[m]:
                return m
            elif nums[left]>nums[m]:
                return self.binary_search(left,nums,m-1)
            else:
                return self.binary_search(m+1,nums,right)

    def findMin(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        else:
            return nums[self.binary_search(0, nums, len(nums)-1)]
            
        