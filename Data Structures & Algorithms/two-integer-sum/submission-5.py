class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # we are given a list of numbers and a target value. 
        # We need to go through the list and figure out which
        # two numbers add up to our target value and return the 
        # indices

        indices = []

        # a dict stores the value with its index if we 
        # calculate the target - value each time and check if 
        # thats in the dictionary and if it is we return 
        # that keys index and the index of our current value

        seen = {}
        for i in range(len(nums)):
            num = target - nums[i]
            if (num in seen):
                indices = [seen.get(num), i]
                return indices
            # if its not then we need to add the current number to 
            # the dict
            seen[nums[i]] = i

        