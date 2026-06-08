class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dicts = {}
        for i in s:
            dicts[i] = dicts.get(i, 0)+1

        dictt = {}
        for i in t:
            dictt[i] = dictt.get(i, 0)+1

        if dicts == dictt:
            return True
        else:
            return False