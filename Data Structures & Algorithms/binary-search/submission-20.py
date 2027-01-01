class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        n = len(nums)
        mid = 0

        while l <= r:
            mid = l + (r - l) // 2
            if target < nums[mid]:
                r = mid - 1
            if target > nums[mid]:
                l = mid + 1
            if target == nums[mid]:
                return mid
        return -1