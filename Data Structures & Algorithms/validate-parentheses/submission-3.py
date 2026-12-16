
class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            '(': ')',
            '{': '}',
            '[': ']'
        }

        stack = []

        for bracket in s: 
            # if opening bracket, add to list
            if bracket in pairs:
                stack.append(bracket)
            # if closing bracket, check if matching current closing
            else:
                if len(stack) == 0:
                    return False
                current_opening = stack[-1]
                # pop the opening if matched 
                if pairs[current_opening] is bracket:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0

        