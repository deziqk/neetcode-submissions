class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded_string = ''
        for string in strs:
            encoded_string += str(len(string)) + '#' + string
        print(encoded_string)    
        return encoded_string    
    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i, flag = 0, 0
        length = ''
        while i < len(s):
            if flag == 0:
                if s[i] == '#':
                    length = int(length)
                    flag = 1
                else:    
                    length += s[i]
                i += 1    
            else:
                temp = ''
                while length != 0:        
                    temp += s[i]
                    length -= 1
                    i += 1
                decoded_strs.append(temp)
                flag = 0
                length = ''
        return decoded_strs        