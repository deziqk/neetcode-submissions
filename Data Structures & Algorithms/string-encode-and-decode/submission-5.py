class Solution:

    def encode(self, strs: List[str]) -> str:
            encoded_string = ''
            for string in strs:
                encoded_string += str(len(string)) + '#' + string  
            return encoded_string    
    def decode(self, s: str) -> List[str]:
            decoded_strs = []
            i, length = 0, ''
            while i < len(s):
                if s[i] == '#':
                    leng = int(length)
                    count = 0
                    temp = ''
                    while count < leng:
                        i += 1
                        temp += s[i]
                        count += 1
                    decoded_strs.append(temp)
                    length = ''  
                else:
                    length += s[i]
                i += 1
            return decoded_strs    
                              