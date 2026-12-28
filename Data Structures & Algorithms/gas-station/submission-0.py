class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        w = [0] * len(gas)
        s = 0
        for i in range(len(gas)):
            w[i] = gas[i] - cost[i]
            s+= w[i]

        print(w)
        if s<0:
            return -1

        index = -1
        start = 0
        q = deque([(weight, i) for i, weight in enumerate(w)])

        while q:
            elem = q.popleft()
            if start + elem[0] < 0:
                q.append((start + elem[0], -1))
                start = 0
            
            else:
                index = elem[1] if start == 0 else index
                start += elem[0]

        return index