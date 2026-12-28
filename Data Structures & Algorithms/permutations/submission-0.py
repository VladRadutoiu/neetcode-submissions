class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        def func(li):
            if len(li) == len(nums):
                func.list.append(li)
                return
            
            for num in nums:
                if num not in li:
                    func(li + [num])

        func.list = []
        func([])

        return func.list