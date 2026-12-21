class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        def merge_sort(x):
            if len(x)<=1:
                return x
            mid=len(x)//2
            l=merge_sort(x[:mid])
            r=merge_sort(x[mid:])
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
        e=merge_sort(heights)
        c=0
        for i in range(len(heights)):
            if e[i]!=heights[i]: c+=1
        return c