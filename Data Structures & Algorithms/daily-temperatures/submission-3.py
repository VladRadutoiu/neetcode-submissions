class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        result = [0 for i in range(len(temperatures))]
        
        stack = []
        stack.append((temperatures[0],0))

        for i in range(1, len(temperatures)):
            while len(stack) > 0 and temperatures[i] > stack[-1][0]:
                top = stack.pop()
                result[top[1]] = i - top[1]
                
            stack.append((temperatures[i],i))
        
        return result
            
            