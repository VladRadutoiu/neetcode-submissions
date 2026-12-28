class Solution:
    def checkValidString(self, s: str) -> bool:
        
        def func(i, open):
            if open < 0:
                return
            
            if i >= len(s):
                if open == 0:
                    func.ok = True
                return


            if not func.ok:

                remaining = len(s) - i

                if open - remaining > 0:
                    return

                if s[i] == '*':
                    func(i + 1, open)
                    func(i + 1, open + 1)
                    func(i + 1, open - 1)
                if s[i] == '(':
                    func(i + 1, open + 1)
                if s[i] == ')':
                    func(i + 1, open - 1)

        func.ok = False

        func(0,0)

        return func.ok
