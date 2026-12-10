class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        power = 1
        unsigned = ""

        while n>0:
            if n%2 == 1:
                unsigned+="1"
            else:
                unsigned+="0"
            n = n//2
        
        leading = ""
        for i in range(32-len(unsigned)):
            leading+="0"
        
        unsigned = leading + unsigned[::-1]
        
        for i in range(len(unsigned)):
            if unsigned[i] == "1":
                res+=power
            power*=2
        
        return res