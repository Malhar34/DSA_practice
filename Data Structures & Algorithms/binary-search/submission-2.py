class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # I am given a list of integers and a target
        # I need to return the index of the target if it exists and if not -1 

        # example on paper
        # can the list be empty? Are there any repeat numbers? Can the target be none?

        # simple way: use a for loop and return the target if found

        # my plan: since its sorted I can find the middle and compare it with my target
        # if its bigger I remove the left side, if smalled I remove the right. 
        # time would be O(logn) since I am cutting it in half each time
        # space is O(1) since i know ill be filling a few variables only
        lo = 0
        high = len(nums) - 1
        while (lo <= high):
            mid = (lo + high) // 2
            if (nums[mid] == target):
                return mid
            elif (nums[mid] > target):
                high = mid - 1
            else:
                lo = mid + 1
        return -1


