class Solution:
    def replaceDigits(self, s: str) -> str:
        l="abcdefghijklmnopqrstuvwxyz"
        n=""
        print(l.index('b'))
        for i in range(0,len(s)-1,2):
            n+=s[i]
            n+=l[l.index(s[i])+int(s[i+1])]
        if len(n)!=len(s):
            n+=s[-1]
        return(n)