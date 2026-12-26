class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
    
        # return the position of target, if its not there return where it would go
        lo = 0
        high = len(nums) - 1
        while lo <= high:
            mid = (lo + high) // 2 # drops the decimal
            if (nums[mid] == target):
                return mid
            elif (nums[mid] > target):
                high = mid - 1
            else:
                lo = mid + 1
        return lo