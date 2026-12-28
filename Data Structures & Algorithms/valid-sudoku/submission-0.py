class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # check lines
        for line in board:
            di = {}
            for el in line:
                if el in di and el != '.':
                    return False
                di[el] = True
        
        print('here')
        # check cols
        for i in range(len(board)):
            di = {}
            for j in range(len(board)):
                if board[j][i] in di and board[j][i] != '.':
                    return False
                di[board[j][i]] = True

        # check matrices
        for i in range(0, len(board), 3):
            for j in range(0, len(board), 3):
                di = {}
                for index1 in range(i,i+3):
                    for index2 in range(j, j+3):
                        if board[index1][index2] in di and board[index1][index2] != '.':
                            return False
                        di[board[index1][index2]] = True

        return True

        
