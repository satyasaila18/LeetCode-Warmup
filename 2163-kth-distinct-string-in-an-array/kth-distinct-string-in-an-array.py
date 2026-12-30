class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for i in arr:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for i,j in freq.items():
            if j==1:
                k-=1
                if k==0:
                    return i
        return ''
        