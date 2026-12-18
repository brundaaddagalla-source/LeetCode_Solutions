class Solution:
    def peakIndexInMountainArray(self, a: list[int]) -> int:
        low=0
        high=len(a)-1
        while low<=high:
            mid=low+(high-low)//2
            if a[mid]>a[mid+1]:
                high=mid-1
            else:
                low=mid+1
        return low