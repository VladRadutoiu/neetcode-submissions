import copy

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        def updatePositions(i, j, board):
            for index in range(n):
                board[i][index] = 1

            for index in range(n):
                board[index][j] = 1

            start, end = i + 1, j -1

            while start < n and end >= 0:
                board[start][end] = 1
                start +=1
                end -=1

            start, end = i + 1, j + 1

            while start < n and end < n:
                board[start][end] = 1
                start +=1
                end +=1

            start, end = i-1, j-1

            while start >= 0 and end >= 0:
                board[start][end] = 1
                start -=1
                end -=1

            start, end = i -1, j +1

            while start >= 0 and end < n:
                board[start][end] = 1
                start -=1
                end +=1

            # for row in board:
            #     print(row)
            # print('_________')            


        def func(queens, board, level, positions):

            if queens == 0:
                # print('Found combination')
                result = []
                for pair in positions:
                    row = '.' * n
                    row = row[:pair[1]] + 'Q' + row[pair[1] + 1:]
                    result.append(row)
                # print(result)
                func.combinations.append(result)
                return

            if level >= n:
                return

            for j in range(len(board[level])):
                if board[level][j] == 0:
                    # print(f'Can put queen on level: {level}, j: {j}')
                    copyBoard = copy.deepcopy(board)
                    updatePositions(level,j, copyBoard)
                    func(queens - 1, copyBoard, level + 1, positions + [(level, j)])
        
        func.combinations = []
        for i in range(n):
            board = [[0 for i in range(n)] for i in range(n)]
            updatePositions(0, i, board)
            func(n-1, board, 1, [(0,i)])
            
        return func.combinations
                        
                