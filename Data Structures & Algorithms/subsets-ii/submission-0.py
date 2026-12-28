class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        def func(li, index):
            if index == len(nums):
                if li not in func.list:
                    func.list.append(li)
                return
            if li not in func.list:
                func.list.append(li)
            for i in range(index, len(nums)):
                func(li + [nums[i]], i + 1)
            

        func.list = []
        func([], 0)

        return func.list