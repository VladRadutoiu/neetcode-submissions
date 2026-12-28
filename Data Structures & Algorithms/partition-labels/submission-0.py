class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        if len(s) == 0:
            return []

        di = {}

        for i in range(len(s)):
            if s[i] not in di:
                di[s[i]] = [i]

            else:
                di[s[i]].append(i)
        

        lists = []
        for sub in di.values():
            lists.append(sub)

        print(lists)

        res = []
        start = lists[0]

        for i in range(1, len(lists)):
            if lists[i][0] < start[-1]:
                start = start + lists[i]
                start.sort()
            else:
                res.append(len(start))
                start = lists[i]

        res.append(len(start))


        return res