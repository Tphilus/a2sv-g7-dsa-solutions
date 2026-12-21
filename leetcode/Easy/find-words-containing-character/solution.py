
class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        output = []

        for i, num in enumerate(words):
            if x in num:
                output.append(i)
        return output