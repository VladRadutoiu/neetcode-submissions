class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # visited = {}
        # count = {}
        # res = []
        # for i in range(0, len(strs)):
        #     result = [strs[i]]
        #     if i in visited and visited[i]:
        #         continue

        #     for j in range(i + 1, len(strs)):
        #         if len(strs[j]) != len(strs[i]):
        #             continue
        #         anagram = True

        #         for c in strs[i]:
        #             if j in count:
        #                 if c in count[j]:
        #                     if strs[i].count(c) != count[j][c]:
        #                         anagram = False
        #                         break
        #             if c not in strs[j]:
        #                 anagram = False
        #                 break
        #             if j not in count:
        #                 count[j] = {}
        #             count[j][c] = strs[j].count(c)
        #             if i not in count:
        #                 count[i] = {}
        #             count[i][c] = strs[i].count(c)
                    
        #             if count[i][c] != count[j][c]:
        #                 anagram = False
        #                 break
                    
        #         if anagram:
        #             result.append(strs[j])
        #             visited[j] = True
        #     visited[i] = True
        #     res.append(result)
        # return res
        res = {}
        for string in strs:
            freq = {}
            for c in sorted(string):
                freq[c] = freq[c] + 1 if c in freq else 1
            key = ''
            for k,v in freq.items():
                key = key + k + str(v)
            res[key] = res[key] + [string] if key in res else [string]
        return list(res.values())
            
        