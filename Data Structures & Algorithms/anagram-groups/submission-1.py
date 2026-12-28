from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)

        for i in range(len(strs)):
            curr = "".join(sorted(strs[i]))
            d[curr].append(strs[i])

        return list(d.values())