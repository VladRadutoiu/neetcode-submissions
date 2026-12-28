class Solution:
    def canJump(self, nums: List[int]) -> bool:
        

        jumps = [0] * len(nums)
        rem = 1

        for i in range(len(nums)):
            if rem == 0:
                return False

            if nums[i] >= rem:
                rem = nums[i]
            else:
                rem -= 1
        

        return True
            