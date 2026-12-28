class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq[num] + 1 if num in freq else 1
        freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
        res = []
        for key,v in freq.items():
            res.append(key)
            k-=1
            if k == 0:
                break
        
        return res
