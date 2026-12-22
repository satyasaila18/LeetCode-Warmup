class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for i in s:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        if len(freq)<=k:
            return 0
        sc=sorted(freq.values())
        dell=0


        while len(sc)>k:
            dell+=sc.pop(0)
        return dell