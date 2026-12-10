class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        temp=set(nums)
        maxCount=0

        for i in nums:
            if i-1 not in temp:
                count=1
                current=i
                while (current+1) in temp:
                    count+=1
                    current+=1
                    
                maxCount=max(count,maxCount)



        return maxCount
            
        