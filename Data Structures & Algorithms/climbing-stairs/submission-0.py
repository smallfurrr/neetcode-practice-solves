class Solution:
    def climbStairs(self, n: int) -> int:
        waysFrom = [-1] * n

        # This function returns the number of ways 
        # to reach the top from a certain step 
        def countWays(step):
            # We reached the top, so this way is valid
            # Count it as one way
            if step == n:
                return 1
            # We overshot the top
            # This way is not valid so don't count it
            if step > n:
                return 0
            # We already found the # of ways from this step
            if waysFrom[step] != -1:
                return waysFrom[step]

            # The number of ways if I take either one step up or 2 steps up - my immediate options from that step
            waysFrom[step] = countWays(step + 1) + countWays(step + 2)
            return waysFrom[step]

        return countWays(0)