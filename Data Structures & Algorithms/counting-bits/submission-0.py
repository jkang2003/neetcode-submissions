class Solution:
    def countBits(self, n: int) -> List[int]:
        out = []
        
        for i in range(n+1):
            count = 0
            curr = i
            while curr>0:
                if curr%2 == 1:
                    count+=1
                curr = curr//2
            
            out.append(count)
        
        return out