class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        d = {}
        found = {}
        for i in range(0, len(nums)):
            if nums[i] not in d:
                d[nums[i]] = {i:1}
            else:
                d[nums[i]][i] = 1

        res = []
        for i in range(0, len(nums)):
            for j in range(i+1, len(nums)):
                missing = 0 - (nums[i] + nums[j])
                if missing in d:
                    if nums[i] == nums[j]:
                        if len(d[missing].keys()) == 2:
                            continue
                    if nums[i] == missing:
                        if len(d[missing].keys()) == 1:
                            continue
                    if nums[j] == missing:
                        if len(d[missing].keys()) == 1:
                            continue
                    pair = [nums[i], nums[j], missing]
                    pair.sort()
                    key = str(pair[0]) + str(pair[1]) + str(pair[2])
                    if key not in found:
                        res.append(pair)
                        found[key] = 1

        return res