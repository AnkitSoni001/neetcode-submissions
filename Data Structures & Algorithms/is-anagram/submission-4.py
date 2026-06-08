class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        maps= {}

        for i in s:
            if i not in maps:
                maps[i]=1
            else:
                maps[i]+=1
                
        for i in t:
            if i not in maps:
                return False
            else:
                maps[i]-=1
        
        for i in maps.values():
            if i!=0:
                return False
        return True
        