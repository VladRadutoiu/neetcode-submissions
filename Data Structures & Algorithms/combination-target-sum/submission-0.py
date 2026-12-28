class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        def func(li, index):
            if sum(li) > target:
                return

            if sum(li) == target:
                func.list.append(li)
                return

            for i in range(index, len(nums)):
                func(li + [nums[i]], i)


        func.list = []

        func([], 0)

        return func.list