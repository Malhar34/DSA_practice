class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        visited = set()
        for i in nums: # uncover one at a time
            if (i in visited):
                return True
            visited.add(i)
        return False
        

        
    def even_positions(nums) -> list:
              arr: list = []
              for i, j in enumerate(nums):
                      if (j % 2 == 0):
                           arr.append(i)
              return arr
    
    
    
    def first_repeat(nums) -> int:
        # Return the first number that shows up a second time or -1
        # the input is a given list of values
        # we are going to go through this list and check it for a duplicate number
        # once we find the first one that repeats we return it, if there are none then return -1
        
        # we can do this using a set and adding each number to the set 
        # until it doesnt work since sets only add unique values 

        visited = set() # creates the set
        for i in nums: # starts a loop through our given list so we can check for duplicates
            if (i in visited): # checks if that number exists twice
                return i
            visited.add(i) # adds that number if we have never seen it before so on the next iteration we can compare the next number to it

        return -1

    def share_any(a, b) -> bool:
        # return true if the lists have any number in common
        # the input is 2 lists of numbers
        # we have to go through both and compare if they have any of the same numbers in common
        # We can use a set and add the numbers of one of them to it completely then just compare the second lists
        # numbers to it and have a check of if we have seen that number in the set already and return true
        # if the condition is met

        visited = set()
        for i in a:
            visited.add(i) 
        for i in b:
            if (i in visited):
                return True
        return False
        










