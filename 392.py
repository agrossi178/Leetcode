### LeetCode 75 - Q11

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        array1 = list(t)

        ## If s is nothing, just return True
        if len(s) < 1:
            return True
        
        index = 0

        ## Otherwise iterate through t, looking for character at position index in s.
        ## If that character is found, increase the index in the string.
        ## Repeat until the index is the length of the string (entire string was found in t hence True).
        ## Or until the iteration through t ends (string wasn't found).
        for i in array1:
            if s[index] == i:
                index += 1
                if index == len(s):
                    return True
        return False