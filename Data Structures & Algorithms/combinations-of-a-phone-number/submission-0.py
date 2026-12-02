class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        hm = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz",
        }

        result = []
        def helper(path, remaining):
            if not remaining:
                result.append(path)
                return
            for letter in hm[remaining[0]]:
                helper(path+letter, remaining[1:])
        helper("", digits)
        return result
