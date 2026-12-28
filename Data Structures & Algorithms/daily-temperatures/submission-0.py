class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        li = [0] * len(temperatures)

        start, end = 0, 0

        while end< len(temperatures):
            while end< len(temperatures):
                if temperatures[end] > temperatures[start]:
                    li[start] = end - start
                    break
                end += 1
            
            start += 1
            end = start+ 1
        
        return li
                