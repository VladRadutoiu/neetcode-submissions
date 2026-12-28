class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        if len(grid) == 1:
            return grid[0][0]

        visited = {}
        neighbors = []

        visited[(0,0)] = grid[0][0]
        heapq.heappush(neighbors, (grid[1][0], (1,0), grid[0][0]))
        heapq.heappush(neighbors, (grid[0][1], (0,1), grid[0][0]))

        while neighbors:
            currentValue, nextNeighbor, previousWater = heapq.heappop(neighbors)


            # if nextNeighbor[0] < 0 or nextNeighbor[0] >= len(grid):
            #     continue

            # if nextNeighbor[1] < 0 or nextNeighbor[1] >= len(grid):
            #     continue
            # print(f'Node: {nextNeighbor}')

            if nextNeighbor not in visited:
                visited[nextNeighbor] = max(currentValue, previousWater)
                # print(f'First distance: {visited[nextNeighbor]}')
                i, j = nextNeighbor
                if i-1 >= 0 and i-1 < len(grid) and j >= 0 and j < len(grid) :
                    heapq.heappush(neighbors, (grid[i-1][j], (i-1,j), visited[nextNeighbor]))
                
                if i+1 >= 0 and i+1 < len(grid) and j >= 0 and j < len(grid) :
                    heapq.heappush(neighbors, (grid[i+1][j], (i+1,j), visited[nextNeighbor]))

                if i >= 0 and i < len(grid) and j-1 >= 0 and j-1 < len(grid) :
                    heapq.heappush(neighbors, (grid[i][j-1], (i,j-1), visited[nextNeighbor]))

                if i >= 0 and i < len(grid) and j+1 >= 0 and j+1 < len(grid) :
                    heapq.heappush(neighbors, (grid[i][j+1], (i,j+1), visited[nextNeighbor]))
            
            else:
                if previousWater < currentValue:
                    visited[nextNeighbor] = max(currentValue, previousWater)
                
                # print(f'Second distance: {visited[nextNeighbor]}')
                
            
        # for key in visited:
        #     print(f'Key: {key}, value: {visited[key]}')

        # print('----------')


        return visited[(len(grid) - 1, len(grid) - 1)]