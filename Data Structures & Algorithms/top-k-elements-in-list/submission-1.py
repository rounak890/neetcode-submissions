from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        lst = sorted(set(nums), key = lambda e : (c[e]), reverse = True)
        return lst[:k]
