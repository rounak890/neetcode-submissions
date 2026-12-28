class Solution:
    # main issue : strs[i] contains any possible characters out of 256 valid ASCII characters.

    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in strs:
            s += str(len(i)) + "#" + i
        return s

    def decode(self, s: str) -> List[str]:
        print(s)
        lst = []
        i = 0
        # FIRSTLY I KEPT THE CURR = S[I] OUTSIDE LOOP CAUSING ERROR
        # THEN I DID NT ENCOUNTERED WHEN STRING LENGTH IS > 1 DIGIT

        while i < len(s):
            curr = 0
            tp = i
            jump = 0
            while tp < len(s) and s[tp] != "#":
                curr = curr * 10 + int(s[tp])
                jump += 1
                tp += 1
            
            lst.append(s[i+1+jump:i+1+jump+int(curr)])
            i += 1 + jump + int(curr)
            print(i)

        return lst
