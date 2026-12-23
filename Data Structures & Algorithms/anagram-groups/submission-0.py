class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_dict = {}

        for word in strs:
            sorted_word = ("".join(sorted(word)))
            # Create key or add key if not existing, along with word
            word_dict.setdefault(sorted_word, []).append(word)
        
        result = list(word_dict.values())
        return result