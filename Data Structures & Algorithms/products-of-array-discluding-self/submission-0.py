import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[]
        mul=1
        for i in range(len(nums)):
            temp=nums.pop(i)
            mul=math.prod(nums)
            nums.insert(i,temp)
            res.append(mul)
            mul=1


        return res