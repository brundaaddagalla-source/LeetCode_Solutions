class Solution:
    def searchRange(self, a: list[int], target: int) -> list[int]:
        low=0
        high=len(a)-1
        f=-1
        l=-1
        while low<=high:
            mid=low+(high-low)//2
            if a[mid]==target:
                f=mid
                high=mid-1
            elif a[mid]<target:
                low=mid+1
            else:
                high=mid-1
        low=0
        high=len(a)-1
        while low<=high:
            mid=low+(high-low)//2
            if a[mid]==target:
                l=mid
                low=mid+1
            elif a[mid]<target:
                low=mid+1
            else:
                high=mid-1
        return [f,l]
        