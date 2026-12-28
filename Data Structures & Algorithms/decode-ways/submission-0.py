class Solution:
    def numDecodings(self, s: str) -> int:
        
        def func(index):
            if index >= len(s):
                func.num += 1
                return

            num = int(s[index])

            while num <= 26:
                if num == 0:
                    break
                func(index + 1)

                index += 1
                if index < len(s):
                    num = 10* num + int(s[index])
                else:
                    break

        func.num = 0

        func(0)

        return func.num