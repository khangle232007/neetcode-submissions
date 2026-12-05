class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        left, right = 0, len(heights) - 1

        while left < right:
            if heights[left] > heights[right]:
                water = heights[right] * (right - left)
                result = max(result, water)
                right -= 1
            else:
                water = heights[left] * (right - left)
                result = max(result, water)
                left += 1
        return result