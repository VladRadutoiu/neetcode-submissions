class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        if digits == '':
            return []
        
        phone = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z'],
        }

        def func(index, string):
            if index == len(digits):
                func.li.append(string)
                return

            for i in range(0, len(phone[digits[index]])):
                func(index + 1, string + phone[digits[index]][i])

        func.li = []

        func(0, '')
        return func.li