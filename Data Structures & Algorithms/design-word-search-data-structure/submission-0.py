class Node:
    def __init__(self, val=None, next=None):
        self.val = val
        self.word = False
        self.next = next

class WordDictionary:

    def __init__(self):
        self.node = Node(None, {})

    def addWord(self, word: str) -> None:
        index = 0

        def append(node, index):
            if index == len(word):
                node.word = True
                return

            node.next[word[index]] = Node(word[index], {})
            append(node.next[word[index]], index + 1)

            return True

        root = self.node

        while index < len(word) and word[index] in root.next:
            root = root.next[word[index]]
            index += 1

        if index == len(word):
            root.word = True
        else:
            append(root, index)
            

    def search(self, word: str) -> bool:
        def func(node, index):

            if func.found:
                return

            if index == len(word):
                func.found = node.word
                return

            if word[index] == '.':
                for next in node.next.values():
                    func(next, index + 1)

            elif word[index] in node.next:
                func(node.next[word[index]], index + 1)

        func.found = False
        func(self.node, 0)

        return func.found
           