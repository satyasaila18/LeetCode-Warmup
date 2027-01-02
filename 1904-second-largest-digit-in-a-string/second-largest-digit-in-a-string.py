class Solution:
    def secondHighest(self, s: str) -> int:
        d=set(int(i) for i in s if i.isdigit())
        if len(d)<2:
            return -1
        return sorted(d)[-2]
        
            
        