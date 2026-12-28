class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candidates.sort()
        def func(li, index):
            if sum(li) > target:
                return

            if sum(li) == target:
                if li not in func.list:
                    func.list.append(li)
                return

            for i in range(index, len(candidates)):
                func(li + [candidates[i]], i + 1)


        func.list = []

        func([], 0)

        return func.list