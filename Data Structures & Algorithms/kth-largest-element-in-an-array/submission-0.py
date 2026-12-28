class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        li = []
        for num in nums:
            heapq.heappush(li, -1 * num)

        num = -1
        while k > 0:
            num = heapq.heappop(li)
            k-=1

        return -1 * num