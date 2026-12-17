class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        start = 0
        while start < len(nums):
            end = len(nums) - 1
            while end > start:
                if nums[start]+nums[end] == target:
                    return [start,end]
                end -= 1
            start += 1
        


        