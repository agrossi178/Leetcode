### LeetCode 75 - Q15

class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        ## Set of vowels to check if character is a vowel
        vowels = {'a', 'e', 'i', 'o', 'u'}

        max_vowels = current_vowels = 0

        ## Loop over the first window of k to initialise max and current vowels
        for i in range(k):
            if s[i] in vowels:
                max_vowels += 1
                current_vowels +=1
        
        ## i from the position of k will then iterate through the entire list
        ## if the character entering the window (at the end) is a vowel, increase the count
        ## if the character exiting the window (at the start) is a vowel, decrease the count
        ## keep track of the maximum count
        for i in range(k, len(s)):
            
            if s[i] in vowels:
                current_vowels += 1
            if s[i-k] in vowels:
                current_vowels -= 1

            if current_vowels > max_vowels:
                max_vowels = current_vowels
        
        return max_vowels