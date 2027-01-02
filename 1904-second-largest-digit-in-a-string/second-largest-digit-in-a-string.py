class Solution:
    def secondHighest(self, s: str) -> int:
        first = second =-1


        for char in s :
            if char.isdigit():
                d=int(char)

                if d>first:
                    second=first
                    first=d
                elif d<first and d>second:
                    second=d
        return second 