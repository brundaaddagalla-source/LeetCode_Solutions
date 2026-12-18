class Solution:
    def findMin(self, nums: list[int]) -> int:
        low=0
        high=len(nums)-1
        t=nums[high]
        while low<=high:
            mid=low+(high-low)//2
            if nums[mid]<=t:
                high=mid-1
            else:
                low=mid+1
        return nums[low]