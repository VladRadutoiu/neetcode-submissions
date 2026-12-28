def substring(s, k):
 
    ans, temp = 0,0

    di = {}
    for char in s:
        di[char] = char

    aux = k
    for letter in di.values():
        temp = 0
        index = 0
        aux = k
        firstChange = None
        while index < len(s):
            if letter == s[index]:
                temp += 1
                index += 1
            else:
                if aux > 0:
                    if not firstChange:
                        firstChange = index
                    temp += 1
                    aux -=1
                    index += 1
                else:
                    ans = max(ans, temp)
                    temp = 0
                    aux = k
                    if firstChange is not None:
                        index = firstChange + 1
                        firstChange = None
                    else:
                        index += 1

        ans = max(ans, temp)
 
    ans = max(ans, temp)

 
    return ans

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:


        size = substring(s, k)

        remaining = len(s) - size

        return size
        