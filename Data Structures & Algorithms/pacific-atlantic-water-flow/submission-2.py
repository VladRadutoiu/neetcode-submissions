class Node:
    def __init__(self, pacific=None, atlantic=None):
        self.pacific = pacific
        self.atlantic = atlantic

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        nodes = [[Node() for j in range(len(heights[i]))] for i in range(len(heights))]
        
        def func(i, j, previous, visited):

            if i < 0:
                return Node(
                    pacific=True
                )
            
            if i >= len(heights):
                return Node(
                    atlantic=True
                )

            if j < 0:
                return Node(
                    pacific=True
                )
            if j >= len(heights[i]):
                return Node(
                    atlantic=True
                )

            if heights[i][j] > previous:
                return Node()

            if nodes[i][j].pacific and nodes[i][j].atlantic:
                return nodes[i][j]

            if visited[i][j] == 1:
                return Node()

            visited[i][j] = 1

            nodeDown =  func(i + 1, j, heights[i][j], visited)
            nodeUp = func(i - 1, j, heights[i][j], visited)
            nodeRight = func(i, j + 1, heights[i][j], visited)
            nodeLeft = func(i, j - 1, heights[i][j], visited)

            if nodeDown.atlantic or nodeUp.atlantic or nodeLeft.atlantic or nodeRight.atlantic:
                nodes[i][j].atlantic=True

            if nodeDown.pacific or nodeUp.pacific or nodeLeft.pacific or nodeRight.pacific:
                nodes[i][j].pacific=True

            return nodes[i][j]


        for i in range(len(heights)):
            for j in range(len(heights[i])):
                visited = [[0 for v in range(len(heights[w]))] for w in range(len(heights))]
                func(i, j, 1000, visited)

        li = []
        for i in range(len(heights)):
            for j in range(len(heights[i])):
                # print(f'node {i} {j}: atlantic {nodes[i][j].atlantic}, pacific {nodes[i][j].pacific}')
                if nodes[i][j].atlantic and nodes[i][j].pacific:
                    li.append((i,j))

        return li