class Solution:
    def jump(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return 0
        
        jumps = [0] * len(nums)
        rem = nums[0] - 1
        jumps = 1

        for i in range(1, len(nums)):

            if nums[i] > rem and i != len(nums) - 1:
                if rem < len(nums) - i - 1:
                    rem = nums[i] - 1
                    jumps += 1
                else:
                    rem -=1
            else:
                rem -= 1
        

        return jumps