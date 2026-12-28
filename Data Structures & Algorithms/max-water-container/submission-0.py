class Solution:
    def maxArea(self, heights: List[int]) -> int:
        end = len(heights) - 1
        start = 0

        maxS = float('-inf')
        s = 0
        while start < end:
            s = min(heights[start], heights[end]) * (end - start)
            if s > maxS:
                maxS = s
            
            if heights[end] > heights[start]:
                start += 1

            else:
                end -= 1

        return maxS