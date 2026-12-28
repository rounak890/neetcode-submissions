class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        nums = list(c.keys())
        nums.sort(key = lambda x : c[x])
        return nums[-k:]