class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        def search(start, end):
            if start >= end:
                return nums[start]
            
            if nums[start] < nums[end - 1]:
                return nums[start]
            
            
            mij = (start + end) // 2
            print("current mij " + str(mij))

            if nums[mij - 1] > nums[mij]:
                print("inflection point: " + str(mij))
                print(nums[mij])
                return nums[mij]

            if nums[mij] > nums[start]:
                num = search(mij, end)
            else:
                num = search(start, mij)
            return num

        if len(nums) == 1:
            return nums[0]

        num = search(0, len(nums))

        return num

        