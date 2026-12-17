class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        b=set()
        left, right= 0,0
        L=0
        while right<len(s):
            while s[right] in b:
                b.remove(s[left])
                left+=1
            
            b.add(s[right])
            right+=1
            L=max(L, right-left)
            
        return L
            


        