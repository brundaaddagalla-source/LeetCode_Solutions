class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # n=0
        # z=0
        # p=0
        # for i in nums:
        #     if i>0: p+=1
        #     elif i<0: n+=1
        #     else: z+=1
        nums.sort()
        a,b,c,d=nums[-1] , nums[-2], nums[0], nums[1]
        m=max(abs(a*b), abs(c*d), abs(a*c))
        return m*10**5
