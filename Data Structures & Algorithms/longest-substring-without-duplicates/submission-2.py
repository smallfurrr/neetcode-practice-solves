class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start, best = 0, 0
        dupe_check = set()
        chars = list(s)

        for end in range(len(chars)): 
            # Check if already exists in set BEFORE adding
            while chars[end] in dupe_check:
                dupe_check.remove(chars[start])
                start += 1
            # Grow after repating (if needed)
            dupe_check.add(chars[end])
            # Measure
            best = max(best, end - start + 1)
        return best