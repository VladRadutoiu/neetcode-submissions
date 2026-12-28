class Node:
    def __init__(self, val=None, neighbors=None):
        self.val=val
        self.neighbors = neighbors

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        if len(edges) == 0:
            return n
        
        nodes = {}
        parents = []
        visited = {}
        def createGraph(parent, visited):

            if parent is None:
                return

            visited[parent.val] = True

            for edge in edges:
                if edge[0] == parent.val:
                    if edge[1] not in nodes:
                        neigh = Node(
                            edge[1],
                            []
                        )
                        nodes[edge[1]] = neigh
                    else:
                        neigh = nodes[edge[1]]
                    parent.neighbors.append(neigh)

            for neigh in parent.neighbors:
                if neigh.val not in visited:
                    createGraph(neigh, visited)

        revertedEdges = [edge[::-1] for edge in edges]

        # for edge in revertedEdges:
        #     edge.reverse()

        edges = edges + revertedEdges

        for edge in edges:
            if edge[0] not in nodes:
                parent = Node(
                    edge[0],
                    []
                )
                
                nodes[edge[0]] = parent
                # createGraph.cycle = False
                createGraph(parent, visited)
                # if not createGraph.cycle:
                parents.append(parent)


        print([parent.val for parent in parents])
        unusedNodes = 0
        for i in range(n):
            if i not in nodes:
                unusedNodes += 1

        return len(parents) + unusedNodes