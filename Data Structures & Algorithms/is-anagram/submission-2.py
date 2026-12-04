class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_table=[0]*26
        for c in s:
            hash_table[ord(c)-ord('a')]+=1
        for t_c in t:
            hash_table[ord(t_c)-ord('a')]-=1
        for i in range(26):
            if hash_table[i]!=0:
                return False
        return True
