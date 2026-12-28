class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsDict = {}
        for i in range(len(nums), 0, -1):
            if nums[i - 1] not in numsDict:
                numsDict[nums[i-1]] = [i - 1]
            else:
                numsDict[nums[i-1]].append(i - 1)


        for k, v in numsDict.items():
            if target - k == k:
                print("same")
                return [numsDict[target - k][-1], numsDict[target - k][-2]]
            if (target - k) in numsDict:
                return [numsDict[target - k][0], v[0]]
        