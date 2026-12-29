class Solution:
    def isPalindrome(self, s: str) -> bool:
        def rreverse(s):
            if s == "":
                return s
            else:
                return rreverse(s[1:]) + s[0]
        s = s.upper()
        ns = ""
        for i in s:
            if i.isalnum():
                ns += i
        rev = rreverse(ns)
        if rev== ns:
            return True
        else:
            return False