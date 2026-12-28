import heapq
from math import sqrt

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        li = []

        for point in points:
            heapq.heappush(li,
            (
                (sqrt(pow((point[0] - 0),2) + pow((point[1] - 0),2))),
                point
                ))

        response = []

        while k > 0 and li:
            response.append(heapq.heappop(li)[1])
            k -=1

        return response