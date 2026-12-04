class Solution:
    def maximumSubarraySum(self, a: list[int], k: int) -> int:
        d={}
        l=0
        s=0
        m=0
        for r in range(len(a)):
            s=s+a[r]
            ch=a[r]
            if ch not in d:
                d[ch]=1
            else:
                d[ch]=d[ch]+1
            if(r-l+1==k):
                if(len(d)==k):
                    m=max(s,m)
                rc=a[l]
                s=s-rc
                d[rc]=d[rc]-1
                if(d[rc]==0):
                    d.pop(rc)
                l=l+1
        return m