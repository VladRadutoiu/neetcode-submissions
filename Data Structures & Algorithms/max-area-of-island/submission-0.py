class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        visited = [[0 for j in range(len(grid[i]))] for i in range(len(grid))]

        def func(i, j, visited):
            if i >= len(grid) or i < 0:
                return

            if j >= len(grid[i]) or j < 0:
                return

            if grid[i][j] == 1 and visited[i][j] == 0:
                visited[i][j] = 1
                func.area += 1
                func(i+1, j, visited)
                func(i, j + 1, visited)
                func(i -1, j, visited)
                func(i, j -1, visited)
                
            

        maxi = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1 and visited[i][j] == 0:
                    func.area = 0
                    func(i, j, visited)
                    if func.area > maxi:
                        maxi = func.area

        return maxi