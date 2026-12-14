class Solution:
    seen = {}
    
    def encode(self, strs: List[str]) -> str:
        res = ""
        
        for i,s in enumerate(strs):
            self.seen[i] = s
            res+s
        return res
    def decode(self, s: str) -> List[str]:
        slist = []
        l = len(self.seen)
        i = 0
        print(self.seen)
        while i < l:
            slist.append(self.seen[i])
            del self.seen[i]
            i += 1
        return slist


