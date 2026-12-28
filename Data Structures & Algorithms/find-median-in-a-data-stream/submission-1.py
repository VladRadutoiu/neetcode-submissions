import heapq

class MedianFinder:

    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.nums, num)

    def findMedian(self) -> float:
        if len(self.nums) == 1:
            return self.nums[0]
        if len(self.nums) == 2:
            return (self.nums[0] + self.nums[1]) / 2

        if len(self.nums) %2 == 1:
            middle = len(self.nums)//2

            li = heapq.nsmallest(middle + 1, self.nums)

            return li[-1]
        
        else:
            middle = len(self.nums)//2
            # print(middle)
            li = heapq.nsmallest(middle + 1, self.nums)
            # print(li)

            return (li[-1] + li[-2]) / 2
        
        