class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1       

        # Starting values   
        minH = 0
        maxA = 0

        while l < r:
            minH = min(heights[l], heights[r])
            maxA = max(maxA, (r - l) * minH)

            if (heights[r] == minH):
                r -= 1
            else:
                # Allegedly it doesnt matter 
                # which moves if they the same height
                l += 1
        
        return maxA
            

        