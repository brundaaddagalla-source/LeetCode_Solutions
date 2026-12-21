class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        d1={}
        d2={}
        x=[]
        for i in nums1:
            d1[i]=d1.get(i,0)+1
        for i in nums2:
            d2[i]=d2.get(i,0)+1
        for i in d1:
            if i in d2:
                x.extend([i]*min(d1[i], d2[i]))
        return x