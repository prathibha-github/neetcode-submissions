# Time: O(log(min(m, n) + 1)). Extra space: O(1). No logic changes needed.
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m = len(nums1)
        n = len(nums2)
        left_size = (m + n + 1) // 2

        low = 0
        high = m
        while low <= high:
            i = (low + high) // 2
            j = left_size - i
            # partitions
            nums1_left = nums1[i - 1] if i > 0 else float("-inf")
            nums1_right = nums1[i] if i < m else float("inf")

            nums2_left = nums2[j - 1] if j > 0 else float("-inf")
            nums2_right = nums2[j] if j < n else float("inf")

            if nums1_left > nums2_right:
                high = i -  1
            elif nums2_left > nums1_right:
                low = i + 1
            else:
                if (m+n) % 2 == 1:
                    return max(nums1_left, nums2_left)
                else:
                    left_middle = max(nums1_left, nums2_left)
                    right_middle = min(nums1_right, nums2_right)
                    return float(left_middle + right_middle) / 2.0
            
