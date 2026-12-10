class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        place = 2**31
        while n>0:
            if n%2 == 1:
                res+=place
            n//=2
            place/=2

        return int(res)