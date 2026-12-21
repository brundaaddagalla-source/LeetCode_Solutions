class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def merge_sort(nums):
            if len(nums)<=1:
                return nums
            mid=len(nums)//2
            l=merge_sort(nums[:mid])
            r=merge_sort(nums[mid:])
            return merge(l,r)
        def merge(l,r):
            i,j=0,0
            s=[]
            while i<len(l) and j<len(r):
                if l[i]<r[j]:
                    s.append(l[i])
                    i+=1
                else:
                    s.append(r[j])
                    j+=1
            while i<len(l):
                s.append(l[i])
                i+=1
            while j<len(r):
                s.append(r[j])
                j+=1
            return s
        return merge_sort(nums)
