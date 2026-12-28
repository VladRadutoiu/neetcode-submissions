from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        def func(visited, q):
            
            while q:

                i, j, distance = q.popleft()

                if i < 0 or i >= len(grid):
                    continue

                if j < 0 or j >= len(grid[i]):
                    continue

                if grid[i][j] == 0:
                    continue

                if visited[i][j] == 1:
                    if grid[i][j] > distance:
                        grid[i][j] = distance
                    continue

                visited[i][j] = 1
                
                if grid[i][j] == 1 or grid[i][j] > distance:
                    grid[i][j] = distance

                q.append((i +1, j, distance + 1))
                q.append((i -1, j, distance + 1))
                q.append((i, j + 1, distance + 1))
                q.append((i, j - 1, distance + 1))


        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    visited = [[0 for j in range(len(grid[i]))] for i in range(len(grid))]
                    q = deque()
                    q.append((i,j,2))
                    func(visited, q)

        maxi = 2
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    return -1
                if grid[i][j] > maxi:
                    maxi = grid[i][j]

        return maxi - 2