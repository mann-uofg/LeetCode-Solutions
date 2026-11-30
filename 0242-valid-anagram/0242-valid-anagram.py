class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashtable_s = {}
        hashtable_t = {}
        if len(s) != len(t):
            return False
        for char in s:
            if char not in hashtable_s:
                hashtable_s[char] = 1
            else:
                hashtable_s[char] += 1
        for char in t:
            if char not in hashtable_t:
                hashtable_t[char] = 1
            else:
                hashtable_t[char] += 1
        return hashtable_t == hashtable_s