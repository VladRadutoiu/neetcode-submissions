class Node:
    def __init__(self, val=None, neighbors=None):
        self.val=val
        self.neighbors = neighbors

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        
        nodes = {}
        parents = []

        checkBack = False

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
                else:
                    createGraph.cycle = True

        def createGraph2(parent, visited):

            if parent is None:
                return

            visited[parent.val] = True

            for edge in edges:
                if edge[1] == parent.val:
                    if edge[0] not in nodes:
                        neigh = Node(
                            edge[0],
                            []
                        )
                        nodes[edge[0]] = neigh
                    else:
                        neigh = nodes[edge[0]]
                    parent.neighbors.append(neigh)

            for neigh in parent.neighbors:
                if neigh.val not in visited:
                    createGraph2(neigh, visited)
                else:
                    createGraph2.cycle = True

                

        for edge in edges:
            if edge[0] not in nodes:
                parent = Node(
                    edge[0],
                    []
                )
                
                nodes[edge[0]] = parent
                createGraph.cycle = False
                createGraph(parent, {})

                if createGraph.cycle:
                    checkBack = True
                    break

                parents.append(parent)


        if len(parents) > 1:
            checkBack = True


        if checkBack:
            nodes = {}
            parents = []

            edges.reverse()
            for edge in edges:
                if edge[1] not in nodes:
                    parent = Node(
                        edge[1],
                        []
                    )
                    
                    nodes[edge[1]] = parent
                    createGraph2.cycle = False
                    createGraph2(parent, {})

                    if createGraph2.cycle:
                        print('Cycle')
                        return False

                    parents.append(parent)


            if len(parents) > 1:
                print('parent')
                return False

        return True
        
