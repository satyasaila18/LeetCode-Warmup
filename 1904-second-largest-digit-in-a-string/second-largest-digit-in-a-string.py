class Solution:
    def secondHighest(self, s: str) -> int:
        s1=[]
        for i in s:
            if i.isdigit():
                s1.append(int(i))
        s1=list(set(s1))
        s1.sort(reverse=True)
        if len(s1)<2:
            return -1
        return s1[1]
        
            
        