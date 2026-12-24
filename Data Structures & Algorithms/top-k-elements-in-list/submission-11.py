class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_counter = {}
        results = []

        for num in nums:
            freq_counter[num] = freq_counter.get(num, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in freq_counter.items():
            buckets[freq].append(num)
        
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                results.append(num)
                if len(results) ==k:
                    return results


       
  