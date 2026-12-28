from collections import deque

class Node:
    def __init__(self, val=None, neighbors=[]):
        self.val = val
        self.neighbors = neighbors

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        # reverseEdges = [edge[::-1] for edge in edges]

        # edges = edges + reverseEdges


        nodes = {}
        visited = {}

        # def graph(node, visited):
        #     if node is None:
        #         return

        #     visited[node.val] = True

        #     for edge in edges:
        #         if edge[0] == node.val:
        #             if edge[1] not in nodes:
        #                 neigh = Node(
        #                     edge[1],
        #                     []
        #                 )
        #                 nodes[edge[1]] = neigh
        #             else:
        #                 neigh = nodes[edge[1]]

        #             node.neighbors.append(neigh)
        #             if neigh.val not in visited:
        #                 graph(neigh, visited)
        #             else:
        #                 print(f'Edge {node.val} {neigh.val}')

        #     # for neigh in node.neighbors:
        #     #     if neigh.val not in visited:
        #     #         graph(neigh, visited)
        #     #     else:
        #     #         print(f'Edge {node.val} {neigh.val}')

        # for edge in edges:
        #     if edge[0] not in nodes:
        #         node = Node(
        #             edge[0],
        #             []
        #         )
        #         nodes[edge[0]] = node
        #         graph(node,visited)

        # return []

        li = []
        edgesq = deque(edges)
        last = None

        while edgesq:
            edge = edgesq.popleft()
            if edge[0] not in nodes:
                parent = Node(
                    edge[0],
                    []
                )
                nodes[edge[0]] = parent
            else:
                parent = nodes[edge[0]]

            if edge[1] not in nodes:
                target = Node(
                    edge[1],
                    []
                )
                nodes[edge[1]] = target
            else:
                target = nodes[edge[1]]

            parent.neighbors.append(target)
            target.neighbors.append(parent)

            # if target.val in visited or parent.val in visited:
            #         print(f'Edge {parent.val} {target.val}')
                    
            #         last = edge
                # li.append(edge)
                # return edge

            # visited[target.val] = True
            # visited[parent.val] = True


        def findCycle(node, previous, visited):
            if node is None:
                return

            visited[node.val] = True

            for neigh in node.neighbors:
                if neigh.val != previous:
                    if neigh.val in visited:
                        findCycle.edge = [node.val, neigh.val]
                        return
                    else:
                        findCycle(neigh, node.val, visited)

        maxIndex = -1
        for i in range(1, len(edges) + 1):
            findCycle.edge = None
            findCycle(nodes[i], 0, {})

            print(findCycle.edge)

            try:
                index = edges.index(findCycle.edge)
                if index > maxIndex:
                    maxIndex = index
            except:
                index = -1

            try:
                index = edges.index(findCycle.edge[::-1])
                if index > maxIndex:
                    maxIndex = index
            except:
                index = -1


        return edges[maxIndex]

