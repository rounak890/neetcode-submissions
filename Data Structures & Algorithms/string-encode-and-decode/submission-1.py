class Solution:

    def encode(self, strs: List[str]) -> str:
        self.mapp = {}
        ls = ''
        for ind, i in enumerate(strs):
            self.mapp[str(ind)] = i
            ls += (str(ind) + " ")
        
        return ls

    def decode(self, s: str) -> List[str]:
        ls = []
        # print(s.split(' '), self.mapp)
        for i in s.split(' ')[:-1]:
            ls.append(self.mapp[i])

        return ls

