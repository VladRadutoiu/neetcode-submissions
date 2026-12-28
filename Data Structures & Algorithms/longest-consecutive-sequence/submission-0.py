class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) == 0:
            return 0
        
        di = {}
        visited = {}
        for num in nums:
            di[num] = 1

        def func(num):
            if num not in di:
                return 0

            if num in visited:
                return di[num]

            di[num] = di[num] + func(num - 1)

            visited[num] = True

            return di[num]

        for num in nums:
            if num not in visited:
                func(num)
            

        return max(di.values())