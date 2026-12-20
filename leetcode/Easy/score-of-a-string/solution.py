
class Solution:
    def scoreOfString(self, s: str) -> int:
        scores = 0
        for i in range(len(s) - 1):
            scores  += abs(ord(s[i]) - ord(s[i + 1]))
        return scores