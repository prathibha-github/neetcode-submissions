class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return []
        nums = sorted(nums)
        result = []
        def helper(path, remaining):
            if not remaining:
                result.append(path)
                return
            helper(path+[remaining[0]], remaining[1:])
            next_index = 1
            while next_index < len(remaining) and remaining[next_index] == remaining[0]:
                next_index += 1
            helper(path, remaining[next_index:])
        
        helper([], nums)
        return result