class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i in range(len(nums)):
            number_to_find = target - nums[i]
            if number_to_find in d:
                return [d[number_to_find], i] 
                
            d[nums[i]] = i
            