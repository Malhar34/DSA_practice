class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # using a dictionary we can track how many times each letter shows up
        # in each string

        # we are given two strings and we need to go through them and 
        #figure out if both have the same exact letters and return true or false

        # intializing our two dictionaries
        dict1 = {} 
        dict2 = {}

        for letter in s: # for each letter add it to the dictionary with its count
            dict1[letter] = dict1.get(letter, 0) + 1 # if it already exists get it: for "aab" a:1, a:2, then b:1
        
        for letter in t: # same thign for the next string
            dict2[letter] = dict2.get(letter, 0) + 1 
        
        if (dict1 == dict2):
            return True
        return False
