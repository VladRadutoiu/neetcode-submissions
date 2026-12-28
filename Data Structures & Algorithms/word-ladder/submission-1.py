class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        def diff_letters(a,b):
            return sum ( a[i] != b[i] for i in range(len(a)) )

        def func(word, visited, transform):
            if word == endWord:
                func.transform = min(transform, func.transform)
                return

            for i in range(len(wordList)):
                if i not in visited:
                    if diff_letters(word, wordList[i]) == 1:
                        func(wordList[i], visited + [i], transform + 1)
        
        func.transform = 999
        func(beginWord, [] , 1)

        return func.transform if func.transform != 999 else 0
