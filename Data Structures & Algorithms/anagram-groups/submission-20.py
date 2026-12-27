class Solution:
    
    def get_signature(self, word):
        signature = [0 for i in range(26)]
        for char in word:
            signature[ord(char)-97]+=1
        return tuple(signature)     

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}

        for word in strs:
            signature = self.get_signature(word)
            if signature in map:
                map[signature].append(word)

            else:
                map[signature] = [word]   


        anagram_groups = []
        for _, val in map.items():
            anagram_groups.append(val)         


        return anagram_groups     