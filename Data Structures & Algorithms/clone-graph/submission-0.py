# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:

        if not node:
            return

        createdNodes = {}

        def func(node, parent, visited):
            if node is None:
                return

            visited[node.val] = True

            for neighbor in node.neighbors:
                if neighbor.val not in createdNodes:
                    newNode = Node(
                        neighbor.val,
                        []
                    )
                    createdNodes[neighbor.val] = newNode
                else:
                    newNode = createdNodes[neighbor.val]

                if neighbor.val not in visited:
                    func(neighbor, newNode, visited)

                parent.neighbors.append(newNode)

        parent = Node(
            node.val,
            []
        )
        createdNodes[node.val] = parent
        func(node, parent, {})

        return parent


        
        