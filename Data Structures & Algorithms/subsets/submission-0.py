class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        def func(li, index):
            if index == len(nums):
                func.list.append(li)
                return
            func.list.append(li)
            for i in range(index, len(nums)):
                func(li + [nums[i]], i + 1)
            

        func.list = []
        func([], 0)

        return func.list