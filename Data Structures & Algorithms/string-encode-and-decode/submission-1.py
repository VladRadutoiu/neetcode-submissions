class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ''
        for string in strs:
            result = result + "#" + str(len(string)) + "#"
            for c in string:
                result += "*" + str(list(c.encode('ascii'))[0]) + "*"
        print(result)
        return result

    def decode(self, s: str) -> List[str]:
        i = 0
        count = 0
        string = ''
        code = ''
        star = 0
        res = []

        while i < len(s):
            if count != 0:
                code += s[i]
                if s[i] == '*':
                    count -= 1
                    star += 1
                if star == 2:
                    star = 0
                    string += chr(int(code[1:-1]))
                    code = ''
                i += 1
            if i >= len(s):
                res.append(string)
                break
            if s[i] == "#":
                res.append(string)
                i+=1
                count = ''
                string = ''
                while s[i] != "#":
                    count += s[i]
                    i+=1
                i += 1
                count = int(count) * 2
                if i >= len(s):
                    res.append(string)
                    break

                        
        
        return res[1:]