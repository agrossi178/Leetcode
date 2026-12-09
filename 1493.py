### LeetCode 75 - Q17

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        start = 0
        zero = -1
        max_length = 0

        ## Each iteration observe the length of the current window to find the largest

        for i in range(len(nums)):
            ## The process behind this is a window will continue until it encounters a zero.
            ## Once it does, the zero's position will be noted, and the start of the next window
            ## will continue expanding until finding another zero.
            if nums[i] == 0:
                start = zero + 1
                zero = i
                
            ## Each iteration observe the length of the current window to find the largest
            max_length = max(max_length, i - start)
        
        return max_length