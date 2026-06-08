class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mapa = {}
        for i in range (len(nums)):
            if nums[i] not in mapa:
                mapa[nums[i]]=1
            else:
                mapa[nums[i]]+=1
        for val in mapa.values():
            if val>1 : 
                return True
        return False