# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l , r = 1, n
        first_bad=n

        while l<=r:
            mid= (l+r)//2

            if isBadVersion(mid):
                first_bad=mid
                r =mid-1
            else:
                l=mid+1

        return first_bad #first_bad is like a backup answer. Whenever you find a better possible answer, you replace the previous one. This is a very common technique in binary search problems where you need to find the first or last occurrence of something.