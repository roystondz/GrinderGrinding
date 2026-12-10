class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        j= len(heights)-1
        maxWater=0
        while i<=j:
            length=(j-i)
            size=length*min(heights[i],heights[j])
            maxWater=max(maxWater,size)
            if heights[i]>heights[j]:
                j=j-1
            else:
                i=i+1

        return maxWater


