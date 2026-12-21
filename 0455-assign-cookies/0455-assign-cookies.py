class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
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
        g=merge_sort(g)
        s=merge_sort(s)
        c,i,j=0,0,0
        while i<len(s) and j<len(g):
            if s[i]>=g[j]:
                c+=1
                i+=1
                j+=1
            else:
                i+=1
        return c