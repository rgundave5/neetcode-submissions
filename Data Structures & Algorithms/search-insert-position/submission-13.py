class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        res = len(nums)

        while l <= r:
            mid = (r + l) // 2
            if nums[mid] > target:
                r = mid - 1
                res = mid
            elif nums[mid] < target:
                l = mid + 1
            else:
                return mid
        return res
