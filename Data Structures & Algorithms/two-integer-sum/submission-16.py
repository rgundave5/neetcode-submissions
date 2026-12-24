class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, num in enumerate(nums):
            if target - num in seen:
                val2 = target - num
                if val2 in seen:
                    return [seen[val2], i]
            seen[num] = i
 