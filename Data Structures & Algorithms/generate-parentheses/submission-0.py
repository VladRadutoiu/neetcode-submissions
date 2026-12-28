class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        def create(string, openP, closedP):
            
            if openP > n or closedP > n:
                return

            if openP + closedP == 2 * n:
                create.li.append(string)
                return

            if closedP > openP:
                return
            
            create(string + '(', openP + 1, closedP)
            create(string + ')', openP, closedP + 1)

        create.li = []
        create('', 0, 0)

        return create.li