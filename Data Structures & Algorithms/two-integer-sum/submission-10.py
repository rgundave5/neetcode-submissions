class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 2:
            return [0,1]
        
        seen = {}
        for idx, num in enumerate(nums):
            needed = target - num
            if needed in seen:
                return [seen[needed], idx]
            seen[num] = idx