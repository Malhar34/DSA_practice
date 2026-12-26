class Solution:
    def search(self, nums: List[int], target: int) -> int:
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
        return -1