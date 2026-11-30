class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res=-float('inf')
        cur=0
        for num in nums:
            cur+=num
            #print('cur:'+str(cur))
            if cur>res:
                #print('enter s2')
                res=cur
            if cur<0:
                #print('enter s1')
                cur=0
        return res