class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        b=len(digits)-1
        if digits[b]!=9:
            digits[b]+=1
            return digits
        else:
            i=b
            while digits[i]+1==10:
                digits[i]=0
                i-=1
            if  i>-1:
                digits[i]+=1
                return digits
            else:
                return [1 if i==0 else 0 for i in range(b+2)]
        