class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if not nums:
            return []
        result = []
        def helper(path, remaining, amount_left):
            if amount_left == 0:
                result.append(path)
                return
            if amount_left < 0 or not remaining:
                return
            helper(path + [remaining[0]], remaining, amount_left - remaining[0])
            helper(path, remaining[1:], amount_left)
        
        helper([], nums, target)
        return result
        