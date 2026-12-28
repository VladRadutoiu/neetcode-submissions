class Solution:
    def trap(self, height: List[int]) -> int:
        
        prev = height[0]
        waterLR = [0]
        for i in range(1, len(height)):
            if height[i] >= prev:
                waterLR.append(0)
                prev = height[i]
            
            if height[i] < prev:
                waterLR.append( prev - height[i])

        prev = height[-1]
        waterRL = [0]
        for i in range(len(height) - 2, -1, -1):
            if height[i] >= prev:
                waterRL.append(0)
                prev = height[i]
            
            if height[i] < prev:
                waterRL.append( prev - height[i])

        waterRL.reverse()
        total = 0

        for i in range(0, len(waterLR)):
            total += min(waterLR[i], waterRL[i])

        return total

