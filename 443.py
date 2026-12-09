### LeetCode 75 - Q9

class Solution:
    def compress(self, chars: list[str]) -> int:
        
        i = 0
        index = 0

        ## Iterate through entire array
        while (i < len(chars)):
            group = 1
            ## Increase group size if the following character is equal to the present one 
            ## and is within the bounds of the array
            while (group + i) < len(chars) and chars[i] == chars[group+i]:
                group += 1
            
            ## Insert the tracked character where it begins
            chars[index] = chars[i]
            ## Increase index to insert the number of repetitions if it repeats more then once
            index +=1
            if group != 1:
                ## Split the integer into a list of strings (important if group is greater then
                ## a one digit number)
                string = str(group)
                chars[index:index+len(string)] = list(string)
                ## Increase index to be just after the last inserted number, preparing for more character
                ## and number insertions in future
                index += len(string)
            ## Increase i to be at the position of the next character group
            i +=group
        ## The index will end at the last position of insertions, hence the length of the array that is relevant
        return index