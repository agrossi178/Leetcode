### LeetCode 75 - Q16

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        greatest = 0
        start = 0
        end = 0
        
        ## Iterate through nums while the end of the window is within bounds
        while end < len(nums):

            ## Reduce remaining available zeros when a zero is found
            if nums[end] == 0:
                k -= 1

            ## if k is less then zero, move the start of the window forward
            while k < 0:
                if nums[start] == 0:
                    k += 1
                start += 1

            ## Update greatest count using window size
            if greatest < end - start + 1:
                    greatest = end - start + 1
            end += 1

        return greatest