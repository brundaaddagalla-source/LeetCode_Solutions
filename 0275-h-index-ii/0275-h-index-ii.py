class Solution:
    def hIndex(self, citations: list[int]) -> int:
        low=0
        high=len(citations)-1
        while low<=high:
            mid=low+(high-low)//2
            if len(citations)-mid==citations[mid]:
                return len(citations)-mid
            elif citations[mid]<len(citations)-mid:
                low=mid+1
            else:
                high=mid-1
        return len(citations)-low