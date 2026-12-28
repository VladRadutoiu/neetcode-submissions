class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ''

        n = len(s)

        di = {}
        for letter in t:
            if letter in di:
                di[letter]['total'] += 1
            else:
                di[letter] = {
                    'actual': 0,
                    'total': 1
                }

        end, start = 0,0
        aux = t
        finalS = s
        while end < n and start < n:

            while end < n:
                if s[end] in di:
                    di[s[end]]['actual'] += 1

                aux = aux.replace(s[end], '', 1)

                end += 1
                if aux == '':
                    break

            if end == n and start == 0 and aux != '':
                return ''
            while start < end:
                if s[start] in di:
                    di[s[start]]['actual'] -= 1
                    if di[s[start]]['actual'] < di[s[start]]['total']:
                        aux += s[start]
                        start += 1
                        break
                start += 1
            if len(s[start - 1: end]) < len(finalS):
                # print(di)
                finalS = s[start - 1: end]

        return finalS