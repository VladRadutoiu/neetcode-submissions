class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        start, end = 0, k
        n = len(nums)
        li = []

        while end <= n:
            maxi = float('-inf')
            print(nums[start: end])
            for i in range(start, end):
                if nums[i] > maxi:
                    maxi = nums[i]
            li.append(maxi)

            end+=1
            start+=1

        return li

