class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        arr.sort(key=lambda x: (d[x],-x))
        x=arr[k:]
        print(x)
        return len(set(x))
        