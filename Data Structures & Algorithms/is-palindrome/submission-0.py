class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ''
        rev_s = ''
        s=s.lower()
        ls = set()
        for i in range(26):
            ls.add(chr(i+97))
            if i < 10:
                ls.add(str(i))

        for i in s:
            if i in ls:
                new_s += i
                rev_s = i + rev_s

        # print(s,new_s, rev_s)
        if new_s == rev_s:
            return True
        return False


