class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0

        while n:
            # Strips off one 1 bit
            n = n & (n-1)
            count += 1
        
        return count