class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap= {}
        for i in range (len(strs)):
            sti = ''.join(sorted(strs[i]))
            if sti not in hashmap:
                hashmap[sti]=[]
            hashmap[sti].append(strs[i])
        return list(hashmap.values())