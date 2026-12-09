class Solution(object):
    def reverseStr(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        ch = list(s)

        left = 0
        right = min(k - 1, len(ch) - 1)
        
        while left < len(ch):
            i = left
            j = right
            
            while i < j:
                ch[i], ch[j] = ch[j], ch[i]
                i += 1
                j -= 1
        
            left += 2*k
            right = min(left + k - 1, len(ch) - 1)


        return "".join(ch)
  
