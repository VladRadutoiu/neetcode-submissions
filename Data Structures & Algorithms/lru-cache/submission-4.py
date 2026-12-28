def printNodes(node):
        if node == None:
            return
        print(f"Node key:{node.key} value:{node.value}")
        printNodes(node.next)


class LRUCache:

    
    class Node:
        def __init__(self, key, value):
            self.key = key
            self.value = value
            self.next = None
            self.prev = None

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.usedCapacity = 0
        self.start = None
        self.end = None
        self.d = {}

    def add(self, node):
        if self.start is None:          # empty list
            self.start = node
            self.end = node
            node.next = node
            node.prev = node
            return
        node.next = self.start          # was: node.next = node
        node.prev = self.end
        self.end.next = node
        self.start.prev = node
        self.end = node

    def delete(self, node):
        if node.next == node:           # only node in the list
            self.start = None
            self.end = None
            return
        node.next.prev = node.prev
        node.prev.next = node.next
        if node == self.start:          # keep start and end up to date
            self.start = node.next
        if node == self.end:
            self.end = node.prev

    def get(self, key: int) -> int:
        if key in self.d:
            node = self.d[key]
            self.delete(node)           # delete first, then add
            self.add(node)
            return node.value
        else:
            print(f'No value for key {key}')
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.d:
            node = self.d[key]
            node.value = value          # was missing
            self.delete(node)
            self.add(node)
            return

        if self.usedCapacity < self.capacity:
            self.usedCapacity += 1
        else:
            del self.d[self.start.key]
            self.delete(self.start)

        node = self.Node(key, value)
        self.d[key] = node
        self.add(node)