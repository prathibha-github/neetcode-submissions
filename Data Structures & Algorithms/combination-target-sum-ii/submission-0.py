class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        if not candidates:
            return []
        
        result = []
        candidates = sorted(candidates)
        def helper(path, remaining, amount):
            if amount == 0:
                result.append(path)
                return
            if amount < 0 or not remaining:
                return
                
            helper(path + [remaining[0]], remaining[1:], amount - remaining[0])
            next_index = 1
            while next_index < len(remaining) and remaining[next_index] == remaining[0]:
                next_index += 1
            helper(path, remaining[next_index:], amount)
        
        helper([], candidates, target)
        return result
            