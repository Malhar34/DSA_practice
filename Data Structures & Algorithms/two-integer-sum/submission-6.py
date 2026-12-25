class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # we can add to the dictionary because we need the value and index
        visited = {} # so create that

        for i in range(len(nums)): # number is the index
            # each time we want to go through and calculate the target - number
            # then check if thats in the dict
            # if its not then add it to the dict and move on
            # Next time we do the same check and we might find the two numbers
            search = target - nums[i]
            if (search in visited):
                return [visited.get(search), i]

            visited[nums[i]] = i # adds the number and its index 3:0



    

        