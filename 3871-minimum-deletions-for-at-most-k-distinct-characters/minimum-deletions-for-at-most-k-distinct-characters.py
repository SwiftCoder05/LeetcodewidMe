from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        pile=Counter(s)             #by using like this , it arranges pile of elements with its counts , imagine like building blocks like that number of a , b and c will be piled 
        arrange=sorted(pile.values(), reverse=True) #to sort in descending and based on values we should sort
        return sum(arrange[k:]) #only counting number of alphabets we have that exceeds than k number so we can match k number with string size 


        