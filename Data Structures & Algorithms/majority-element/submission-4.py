class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        length = int(len(nums) / 2)
        tracker = {}
        for num in nums:
            tracker[num] = tracker.get(num, 0) + 1
            if tracker[num] > length:
                return num