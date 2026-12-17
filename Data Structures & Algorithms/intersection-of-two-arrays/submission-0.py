class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        matches = set(nums1) & set(nums2)
        print("matches", matches)
        return list(matches)
