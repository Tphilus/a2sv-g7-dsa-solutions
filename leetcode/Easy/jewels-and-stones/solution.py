
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        sett = set(jewels)
        counts = 0

        for i in stones:
            if i in jewels:
                counts += 1
        
        return counts
        