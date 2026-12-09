### LeetCode 75 - Q10

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        index = 0
        ## Index holds at a zero until a non-zero number is found. Then a swap occurs and insert is pushed
        ## forward until the next 0 is found. Moves all non-zero numbers forward and all zero's backwards.
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[index], nums[i] = nums[i], nums[index]
                index += 1