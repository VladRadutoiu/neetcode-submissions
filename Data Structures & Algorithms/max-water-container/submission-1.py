class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        start, end = 0, len(heights) - 1

        area = 0

        while start < end:
            localArea = min(heights[start], heights[end]) * (end - start)
            area = max(area, localArea)

            if heights[start] >= heights[end]:
                end -= 1
            else:
                start += 1

        return area