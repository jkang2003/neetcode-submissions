"""
at house n we can rob or not rob

if n<the max up until n-1, skip n
else rob n

only difference is we can start at 0 and go up to len-1
or start at 1 and go up to len

"""


class Solution:
    def rob(self, nums: List[int]) -> int:
        twoprev = 0
        prev = 0
        if len(nums) == 1:
            return nums[0]
        for n in range(len(nums)-1):
            temp = max(nums[n]+twoprev, prev)
            twoprev = prev
            prev = temp
        
        max1 = prev
        twoprev = 0
        prev = 0

        for n in range(1, len(nums)):
            temp = max(nums[n]+twoprev, prev)
            twoprev = prev
            prev = temp

        max2 = prev

        return max(max1, max2)