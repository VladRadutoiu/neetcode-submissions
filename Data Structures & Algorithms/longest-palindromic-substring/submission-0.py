class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        start = 0
        end = len(s)
        maxi = float('-inf')
        st = ''
        for i in range(0, len(s)):
            for j in range(i, len(s)):
                start, end = i, j
                while start <= end:
                    if s[start] != s[end]:
                        break
                    start += 1
                    end -=1
                if start > end and j + 1 -i > maxi:
                    # print(s[i: j + 1])
                    maxi = j + 1 - i
                    st = s[i: j + 1]

        return st
        
