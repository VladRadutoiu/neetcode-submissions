class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        def func(i,j,visited, completed):

            if i < 0 or i >= len(board):
                func.good = False
                return
            
            if j < 0 or j >= len(board[i]):
                func.good = False
                return

            if visited[i][j] == 1:
                return

            if board[i][j] == 'X':
                return
            
            visited[i][j] = 1
            completed.append((i,j))
            
            func(i + 1, j, visited, completed) 
            func(i - 1, j, visited, completed)
            func(i, j + 1, visited, completed)
            func(i, j - 1, visited, completed)

        visited = [[0 for w in range(len(board[v]))] for v in range(len(board))]
        for i in range(len(board)):
            for j in range(len(board[i])):
                # print(f'Board {i} {j}: val {board[i][j]}')
                if board[i][j] == 'O':
                    # print(i,j)
                    func.good = True
                    completed = []
                    func(i,j,visited, completed)

                    if func.good:
                        # print(completed)
                        # print('-----------')
                        for v, w in completed:
                            board[v][w] = 'X'
