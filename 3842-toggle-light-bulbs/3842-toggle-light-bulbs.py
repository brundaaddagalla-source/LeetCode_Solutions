class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        x=[]
        for i in bulbs:
            if i in x:
                x.remove(i)
            else:
                x.append(i)
        return sorted(x)

