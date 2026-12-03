class Solution(object):
    def isIsomorphic(self, s, t):
        mapping_stot = {}
        mapping_ttos = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            char_s = s[i]
            char_t = t[i]
            if char_s in mapping_stot:
                if mapping_stot[char_s] != char_t:
                    return False
            else:
                 mapping_stot[char_s] = char_t

            if char_t in mapping_ttos:
                if mapping_ttos[char_t] != char_s:
                    return False
            else:
                 mapping_ttos[char_t] = char_s
        return True
    