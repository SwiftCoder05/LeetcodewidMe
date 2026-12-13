class Solution:
    def replaceDigits(self, s: str) -> str:
        out=list(s) #as we cant edit or change the string we convert it it into list 

        for i in range (1,len(s),2):
            out[i]=chr(ord(s[i-1])+int(s[i]))
        return ''.join(out)
        

        