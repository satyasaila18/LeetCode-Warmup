class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        for i in bulbs:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        target=[]
        for j,k in freq.items():
            if k%2!=0:
                target.append(j)
        return sorted(target)

        