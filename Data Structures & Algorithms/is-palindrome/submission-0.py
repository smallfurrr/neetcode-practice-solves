class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        # Check that the two pointers have not crossed each other
        while left < right: 
            # Do only one of three things per loop instead of trying to do everything
            if not s[left].isalnum():
                left += 1 
            elif not s[right].isalnum():
                right -= 1
            else:
                # both are alphanumeric: compare them (lowercased)
                # if they differ, return False
                if not s[left].lower() == s[right].lower():
                    return False
                # otherwise, move both pointers inward
                left += 1
                right -= 1
        # if the loop finishes without finding a mismatch...
        return True
