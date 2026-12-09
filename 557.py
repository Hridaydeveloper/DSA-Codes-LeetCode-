class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        ch = list(s)

        left = 0
        for i in range(len(ch)):
            if ch[i] == " " or i == len(ch) - 1:
                if ch[i] == " ":
                    right = i - 1
                else:
                    right = i
                
                while left < right:
                    ch[left], ch[right] = ch[right], ch[left]
                    left += 1
                    right -= 1
                    
                left = i + 1

        return "".join(ch)
        
