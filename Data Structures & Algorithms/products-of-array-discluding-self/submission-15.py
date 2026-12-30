class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_list = [1] * n
        suffix_list = [1] * n
        res = [1] * n

        for i in range(1, n):
            prefix_list[i] = prefix_list[i-1] * nums[i - 1]
        for i in range(n - 2, -1, -1):
            suffix_list[i] = suffix_list[i+1] * nums[i + 1]
        for i in range(n):
            res[i] = prefix_list[i] * suffix_list[i]
        return res
