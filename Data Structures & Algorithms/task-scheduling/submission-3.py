class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        hash_table=[0]*26
        for task in tasks:
            hash_table[ord(task)-ord('A')]+=1
        maxvalue=0
        tot=0
        for i in range(26):
            maxvalue=max(maxvalue,hash_table[i])
        for i in range(26):
            if hash_table[i]==maxvalue:
                tot+=1
        return max(len(tasks),(n+1)*(maxvalue-1)+tot)