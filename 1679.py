### LeetCode 75 - Q13

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        ## This method uses two pointers rather than a dictionary as it falls in the two
        ## pointer section in the LeetCode 75


        ## Sort the array 
        nums.sort()

        ## Initialise pointers and count
        left = 0
        right = len(nums)-1
        count = 0

        ## Move inwards from the boundaries, if a pair is greater than sum move right pointer 
        ## inwards and vice versa. Otherwise if they match, move both inwards and increase count.
        while (left < right):
            if nums[left] + nums[right] == k:
                count += 1
                left +=1
                right -= 1
            
            elif nums[left] + nums[right] > k: 
                right -= 1
            else:
                left += 1
        return count