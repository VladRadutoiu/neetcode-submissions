import copy

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        def search(index, word, visited, i, j):
            if i < 0 or j < 0:
                return
            
            if i >= len(board) or j >= len(board[i]):
                return

            if visited[i][j] == 1:
                # if word == "eaabcdgfa":
                #     for viz in visited:
                #         print(viz)
                #     print('-----')
                return

            # print(i, j)
            # if word == "eaabcdgfa":
            #     print(f'searching for: {word[index]}, found: {board[i][j]}')
            if word[index] == board[i][j]:
                visited[i][j] = 1
                index += 1
            else:
                return

            if index == len(word):
                search.found = True
                return


            search(index, word, copy.deepcopy(visited), i + 1, j)
            search(index, word, copy.deepcopy(visited), i, j + 1)
            search(index, word, copy.deepcopy(visited), i - 1, j)
            search(index, word, copy.deepcopy(visited), i, j - 1)
            
            

        li = []
        for word in words:
            search.found = False
            index = 0
            for i in range(len(board)):
                if not search.found:
                    for j in range(len(board[i])):
                        if not search.found:
                            if board[i][j] == word[index]:
                                visited = [[0 for i in range(0, 11)] for i in range(0,11)]
                                search.found = False
                                search(index, word, visited, i, j)
                                if search.found:
                                    li.append(word)

        return li