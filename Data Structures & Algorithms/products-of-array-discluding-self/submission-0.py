class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        def func(index, leftProd):
            if index >= len(nums):
                return 1

            right = func(index + 1, leftProd * nums[index])

            func.li[index] = leftProd * right

            return right * nums[index]
            

        func.li = [1] * len(nums)
        func(0, 1)

        return func.li