### LeetCode 75 - Q14

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        ## Set the initial and current sum to be the beginning window
        current_sum = max_sum = sum(nums[:k])

        ## Iterate until the boundary of the window is the same as the length of the array
        for i in range(len(nums)-k):
            ## Set the window current sum
            current_sum += nums[i+k] - nums[i]
            if max_sum < current_sum:
                max_sum = current_sum

        ## Return the average of the greatest found sum
        return max_sum/k