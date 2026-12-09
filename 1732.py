### LeetCode 75 - Q18

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        altitude = 0
        max_altitude = 0

        ## Iterate through the gain array and add our values one by one to identify current altitude
        ## Keep track of the maximum altitude, amend if current altitude is higher then it
        for i in range(len(gain)):
            altitude += gain[i]
            max_altitude = max(max_altitude, altitude)
        return max_altitude