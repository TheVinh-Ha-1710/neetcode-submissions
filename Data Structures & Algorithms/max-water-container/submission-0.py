class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_height = 0

        while left < right:
            height = min(heights[left], heights[right]) * (right - left)
            max_height = max(height, max_height)

            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        
        return max_height
        