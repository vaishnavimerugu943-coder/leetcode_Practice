# Problem: 4. Median of Two Sorted Arrays
# Day 3

class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        total = m + n
        half = (total + 1) // 2
        left, right = 0, m
        while left <= right:
            i = (left + right) // 2
            j = half - i
            max_left1 = nums1[i-1] if i > 0 else float('-inf')
            min_right1 = nums1[i] if i < m else float('inf')
            max_left2 = nums2[j-1] if j > 0 else float('-inf')
            min_right2 = nums2[j] if j < n else float('inf')
            if max_left1 <= min_right2 and max_left2 <= min_right1:
                if total % 2 == 1:
                    return float(max(max_left1, max_left2))
                else:
                    return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2.0
            elif max_left1 > min_right2:
                right = i - 1
            else:
                left = i + 1
