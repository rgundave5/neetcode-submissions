class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sol = []
        nums.sort()

        for i in range(len(nums) - 2):
            l = i + 1
            r = len(nums) - 1
            needed = - nums[i]
            if i > 0 and nums[i] == nums[i - 1]:
                    continue
            while l < r:
                if nums[l] + nums[r] == needed:
                    sol.append([ nums[i], nums[l], nums[r] ])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
                elif needed - nums[l] > nums[r]: 
                    l += 1
                    continue
                elif needed - nums[l] < nums[r]: 
                    r -= 1
                    continue
        return sol       
