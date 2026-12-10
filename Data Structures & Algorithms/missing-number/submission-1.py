class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        k=0
        nums.sort()
        for i in nums:
            if i !=k:
                return k
            else:
                k+=1

        return k