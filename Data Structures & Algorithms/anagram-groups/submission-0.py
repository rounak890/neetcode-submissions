class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}

        for i in strs:
            srt = ''.join(sorted(i))
            if srt not in d:
                d[srt] = [i]
            else:
                d[srt].append(i)

        ls = []
        for i in d:
            ls.append(d[i])
        
        # print(ls )
        return ls


        