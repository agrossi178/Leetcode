### LeetCode 75 - Q21

from collections import defaultdict
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        ## A default dictionary is the same as a dictionary but when initialised with integers
        ## they are automatically set to 0
        counts = defaultdict(int)

        ## For each value in arr, increase the count for how many times it's seen and store
        ## in the dictionary
        for n in arr:
            counts[n] += 1

        ## Create a list and set of the values stored in the dictionary
        ## The reason for this is sets don't contain duplicates, so if the length
        ## of the set and list are the same it means there are no duplicate occurrences
        occurrences = list(counts.values())
        occurrenceset = set(occurrences)

        if len(occurrences) == len(occurrenceset):
            return True
        else:
            return False