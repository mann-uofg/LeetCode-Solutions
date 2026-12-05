class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for word in strs:
            counts = [0] * 26
            for char in word:
                index = ord(char) - ord('a')
                counts[index] += 1
            new_key = tuple(counts)
            if new_key not in groups:
                groups[new_key] = [word]
            else:
                groups[new_key].append(word)
        return list(groups.values())