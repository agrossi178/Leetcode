### LeetCode 75 - Q12

class Solution:
    def maxArea(self, height: list[int]) -> int:
        
        ## Initialise two pointers on either side of the array and an initial greatest area

        left = 0
        right = len(height) - 1
        area = 0

        ## Move inwards from both boundaries of the array looking for the greatest area
        ## Length times width is the distance in array position times the smaller height of the two pointers
        ## Move the smaller pointer inwards, look for greatest area each time
        ## Repeat until pointers meet in the middle
        
        while (right > left):
            if min(height[left], height[right]) * (right-left) > area:
                area = min(height[left], height[right]) * (right-left)
            
            if height[left] > height[right]:
                right -= 1

            else: 
                left += 1

        return area