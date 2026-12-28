class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        mini = [float('-inf'), -1]

        start = 1
        end = max(piles) + 1

        mij = (start + end) // 2

        while start <= end:
            li = []
            for elem in piles:
                if elem >= mij:
                    li.append(elem//mij if elem %mij == 0 else elem //mij + 1)
                else:
                    li.append(1)
            s = sum(li)
            print(f'mij {mij} sum {s}')
            if s > h:
                start = mij + 1
                mij = (start + end) // 2
                continue
            if s >= mini[0]:
                mini[0] = s
                mini[1] = mij

                end = mij - 1
                mij = (start + end) // 2
            else:
                start = mij + 1
                mij = (start + end) // 2

        # for i in range(1, max(piles) + 1):
        #     li = []
        #     for elem in piles:
        #         if elem >= i:
        #             li.append(elem//i if elem %i == 0 else elem //i + 1)
        #         else:
        #             li.append(1)
        #     s = sum(li)
        #     if s > h:
        #         continue
        #     if s > mini[0]:
        #         mini[0] = s
        #         mini[1] = i
        return mini[1]
