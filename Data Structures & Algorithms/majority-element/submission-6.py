from collections import defaultdict
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counts = defaultdict(int)

        for i in nums:
            counts[i] += 1
        
        return max(counts, key=counts.get)