class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        n = len(height)
        left_max = [0] * n
        right_max = [0] * n

        running_max = height[0]
        for i in range(n):
            running_max = max(running_max, height[i])
            left_max[i] = running_max
        
        running_max = height[n-1]
        for i in range(n-1, -1, -1):
            running_max = max(running_max, height[i])
            right_max[i] = running_max

        total_water = 0
        for i in range(n):
            total_water += min(left_max[i], right_max[i])-height[i]
        return total_water