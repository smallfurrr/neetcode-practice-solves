class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for char in word:
                # Gives index based on 26 char LOWERCASE alphabet (a = 0 etc)
                index = ord(char) - ord('a')
                count[index] += 1
            # Dict keys need to be immutable, hence tuple() 
            result[tuple(count)].append(word)
        
        return list(result.values())