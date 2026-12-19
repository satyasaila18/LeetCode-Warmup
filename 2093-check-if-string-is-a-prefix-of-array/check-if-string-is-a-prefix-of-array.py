from typing import List

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        current = []
        current_length = 0
        target_length = len(s)
        
        for word in words:
            current.append(word)
            current_length += len(word)
            
            if current_length == target_length:
                return "".join(current) == s
            
            if current_length > target_length:
                return False
                
        return False
