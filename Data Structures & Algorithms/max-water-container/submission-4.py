class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1

        max = -99999

        while l < r:

            res = min(heights[l], heights[r]) * (r - l)

            if res > max:
                max = res
            
            if heights[l] <= heights[r]:
                l += 1
            
            else:
                r -= 1
        return max