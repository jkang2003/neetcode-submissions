"""
to get to step n
you can be either at either n-2 or n-1
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2
        
        fib2 = 1
        fib1 = 1
        fib = 2
        for i in range (3, n+1):
            fib2 = fib1
            fib1 = fib
            fib = fib1+fib2
        
        return fib