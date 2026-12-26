class Trie:

    def __init__(self):
        self.root = {}

    def add_word(self, word):

        current_level = self.root
        for char in word:
            if char not in current_level:
                current_level[char] = {}

            current_level = current_level[char]    

        current_level['*'] = True

    def longest_common_prefix(self):
        longest_prefix = ""

        current_level = self.root

        while True:
            size = len(current_level)

            if size != 1:
                return longest_prefix

            if '*' in current_level:
                return longest_prefix

            for char in current_level:
                current_level = current_level[char]
                longest_prefix += char

        return longest_prefix

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        trie = Trie()
        for word in strs:
            trie.add_word(word) 
        
        prefix = trie.longest_common_prefix()
        return prefix