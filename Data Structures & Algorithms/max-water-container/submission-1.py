class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        a=0
        while left<right:
            w=right-left
            h=min(heights[left],heights[right])
            res=h*w
            a=max(res,a)
            if(heights[left]<heights[right]):
                left=left+1
            else:
                right=right-1
        return a

        