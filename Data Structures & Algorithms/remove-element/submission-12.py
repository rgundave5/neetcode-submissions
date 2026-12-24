class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        i = 0
        for num in nums:
            if num != val:
                k+=1
        while i < k:
            if nums[i] == val:
                nums.pop(i)
                nums.append(1)
                i -=1
            i+=1
        return k