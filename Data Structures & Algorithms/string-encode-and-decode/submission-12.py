class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        
        for string in strs:
            size = len(string)
            encoded_str += (f'{size}#{string}')

        return encoded_str

    def decode(self, s: str) -> List[str]:

        decoded = []

        i = 0

        while i < len(s):
            collected_num_str = ""
            print(s[i])
            while s[i] != '#' and i < len(s):
                collected_num_str += (s[i])
                i+=1

            print(collected_num_str)
            collected_num = int(collected_num_str)

            collected_str = s[i+1: i+collected_num+1]
            print(collected_str)
            decoded.append(collected_str)
            i += collected_num+1

        return decoded