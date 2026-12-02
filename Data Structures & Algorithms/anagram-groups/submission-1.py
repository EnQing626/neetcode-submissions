class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        import collections
        dic=collections.defaultdict(list)
        for s in strs:
            hash_table=[0]*26
            for c in s:
                hash_table[ord(c)-ord('a')]+=1
            dic[tuple(hash_table)].append(s)
        #print(dic.values())
        return list(dic.values())