class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        di = {}
        k = len(s1)
        for char in s1:
            di[char] = False
        
        index = 0
        while index < len(s2):
            print(index)
            if s2[index] in di:
                index2 = index
                di[s2[index]] = True
                index +=1
                if index - index2 == k:
                    return True
                while index < len(s2):
                    print(di)
                    if s2[index] in di and di[s2[index]] == False:
                        di[s2[index]] = True
                        index +=1
                    else:
                        index = index2
                        for key in di:
                            di[key] = False
                        break

                    if index - index2 == k:
                        return True
            index += 1

        return False
                    
                    