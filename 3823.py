class Solution(object):
    def reverseByType(self, s):
        """
        :type s: str
        :rtype: str
        """
        ch = list(s)
        letters = set("abcdefghijklmnopqrstuvwxyz")

        i = 0
        j = len(ch) - 1

        # Reverse the lowercase letters
        while i < j:
            if ch[i] not in letters:
                i += 1

            elif ch[j] not in letters:
                j -= 1

            else:
                ch[i], ch[j] = ch[j], ch[i]
                i += 1
                j -= 1
            

        i = 0
        j = len(ch) - 1

        # Reverse the special characters
        while i < j:
            if ch[i] in letters:
                i += 1

            elif ch[j] in letters:
                j -= 1

            else:
                ch[i], ch[j] = ch[j], ch[i]
                i += 1
                j -= 1

        return "".join(ch)
        
