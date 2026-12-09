class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n>0:
            rem = n%2
            res+=rem
            n = n//2
        
        return res