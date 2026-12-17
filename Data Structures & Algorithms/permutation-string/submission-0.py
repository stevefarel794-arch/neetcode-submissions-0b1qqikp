from collections import deque

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        r=len(s1)-1
        p=sorted(list(s1))
        if r >len(s2)-1:
            return False

        l, win=0,deque(s2[:r+1])
        while r<=len(s2)-1:
            if sorted(win)==p:
                return True
            else:
                if r==len(s2)-1:
                    return False
                win.popleft()
                r+=1
                win.append(s2[r])

            
            