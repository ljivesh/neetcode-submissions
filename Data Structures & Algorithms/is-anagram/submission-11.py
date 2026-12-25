class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        hash_set = [0 for i in range(26)]

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            hash_set[ord(s[i])-97]+=1
            hash_set[ord(t[i])-97]-=1        

        for num in hash_set:
            if num !=0:
                return False


        return True        