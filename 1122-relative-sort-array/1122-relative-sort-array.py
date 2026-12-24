class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        d={}
        for i in arr1:
            d[i]=d.get(i,0)+1
        x=[]
        for i in arr2:
            n=d.get(i,-1)
            print(n)
            if n==-1:
                continue
            x.extend([i]*n)
            del d[i]
        l=list(d.keys())
        l.sort()
        for i in l:
            x.extend([i]*d.get(i,-1))
        return x