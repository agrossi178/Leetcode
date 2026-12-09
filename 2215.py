### LeetCode 75 - Q20

class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        ## Change the lists to sets (to remove duplicates)
        nums1, nums2 = set(nums1), set(nums2)
        ans1 = []

        ## If a number exists in both lists, remove it from nums2 set.
        ## If it only exists in nums1, append it to the ans1 list.
        ## This is done instead of altering the set of nums1 as if you do, the set size 
        ## changes and the code fails.
        for num in nums1:
            if num not in nums2:
                ans1.append(num)
            else:
                nums2.remove(num)
        
        ## Return as lists again
        return [ans1, list(nums2)]