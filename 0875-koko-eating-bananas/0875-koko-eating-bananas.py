class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low=1
        high=max(piles)
        r=high
        while low<=high:
            mid=low+(high-low)//2
            x=[(i+mid-1)//mid for i in piles]
            s=sum(x)
            if s<=h:
                r=mid
                high=mid-1
            else:
                low=mid+1
        return r
                