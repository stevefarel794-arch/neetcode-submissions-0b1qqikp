class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        if "a" not in s or "b" not in s or "c" not in s: 
            return 0
        else:
            M={"a":[], "b":[], "c":[]}
            for i in range(len(s)):
                M[s[i]].append(i)
            i=0
            j=0
            k=0
            num=0
            while M["a"][i]!=len(s) and M["b"][j]!=len(s) and M["c"][k]!=len(s):
                b=max(M["a"][i],M["b"][j],M["c"][k])
                num=num+len(s)-b
                if M["a"][i]==min(M["a"][i],M["b"][j],M["c"][k]):
                    i=i+1
                elif M["b"][j]==min(M["a"][i],M["b"][j],M["c"][k]):
                    j=j+1
                else:
                    k=k+1
                
                if i==len(M["a"]) or j==len(M["b"]) or k ==len(M["c"]):
                    break
                    
            return num

           
