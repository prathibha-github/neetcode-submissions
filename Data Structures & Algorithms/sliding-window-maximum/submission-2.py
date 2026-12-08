class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        candidates = deque()
        for i in range(len(nums)):
            window_start = i - k + 1
            while candidates and candidates[0] < window_start:
                candidates.popleft()
            while candidates and nums[candidates[-1]] < nums[i]:
                candidates.pop()
            candidates.append(i)
            if i >= k-1:
                result.append(nums[candidates[0]])
        return result