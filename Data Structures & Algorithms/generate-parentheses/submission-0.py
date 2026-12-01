class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        if n <= 0:
            return []
        result = []
        def helper(path, opened, closed):
            if n == opened == closed:
                result.append(path)
                return
            if opened  < n:
                helper(path+"(", opened + 1, closed)
            if closed < opened:
                helper(path+")", opened, closed + 1)
        
        helper("", 0, 0)
        return result