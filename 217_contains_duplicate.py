class Solution:
    def containsDuplicate(self, l: List[int]) -> bool:
        s=set()
        for p in l:
            if p in s:
                return True
            else:
                s.add(p)
        return False