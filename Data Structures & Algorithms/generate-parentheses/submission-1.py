class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        def func(index, string, open, closed):
            # print(string)
            # print(index)
            # print('____')
            if open + closed >= 2 * n:
                func.li.append(string)
                return

            if open - closed < (2*n - index):
                func(
                    index + 1, string + '(', open + 1, closed
                )
            if closed < open:
                func(index + 1, string + ')', open, closed + 1)

            
        func.li = []
        func(0, '', 0, 0)

        return func.li