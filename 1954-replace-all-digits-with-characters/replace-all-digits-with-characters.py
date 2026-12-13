class Solution:
    def replaceDigits(self, s: str) -> str:
        out=list(s) #as we cant edit or change the string we convert it it into list 

        for i in range (1,len(s),2): #we jump only to the numbers index
            out[i]=chr(ord(s[i-1])+int(s[i])) #ord->letter to dig nd we use int to make that string number a real number which we can add 
        return ''.join(out)


        