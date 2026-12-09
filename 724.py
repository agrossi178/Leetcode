### LeetCode 75 - Q19

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        ## Find the total sum of values in the array
        total = sum(nums)
        current_sum = 0
        
        ## Iterate through all values of the array and see if the sum of all values to the left
        ## of the index is the same as all values to the right. Return the position if that's the
        ## case and if not add the current index value to the sum and continue iterating.
        for i in range(len(nums)):
            if (total - nums[i]) - current_sum == current_sum:
                return i

            current_sum += nums[i]
        ## If a position that satisfies the condition is not found, return -1
        return -1