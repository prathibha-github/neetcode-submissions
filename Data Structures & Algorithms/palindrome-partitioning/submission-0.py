class Solution:
    def partition(self, s: str) -> List[List[str]]:
        if not s:
            return []
        
        def is_palindrome(s):
            start = 0
            end = len(s) - 1
            while start < end:
                if s[start] != s[end]:
                    return False
                start += 1
                end -= 1
            return True
            
        result = []
        def helper(path, remaining):
            if not remaining:
                result.append(path)
                return
            for end in range(1, len(remaining)+1):
                piece = remaining[:end]
                if is_palindrome(piece):
                    helper(path+[piece], remaining[end:])
        
        helper([], s)
        return result