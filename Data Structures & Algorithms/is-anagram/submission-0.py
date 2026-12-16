class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            s_hash,t_hash = dict(),dict()
            for idx in range(len(s)):
                if s[idx] not in s_hash:
                    s_hash[s[idx]] = 1
                else:
                    s_hash[s[idx]] += 1
                
                if t[idx] not in t_hash:
                    t_hash[t[idx]] = 1
                else:
                    t_hash[t[idx]] += 1
            if s_hash == t_hash:
                return True
            else:
                return False
                

        else:
            return False