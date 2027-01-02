class Solution:
    def reverseString(self, s: List[str]) -> None:
        out = []
        for i in range(len(s)):
                out.append(s[-(i+1)])
        for i in range(len(s)):
            s[i] = out[i]
