class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        ch = list(s)
        # hash = {'A': 0, 'E': 1, 'I': 2, 'O': 3, 'U': 4, 'a': 5, 'e': 6, 'i': 7, 'o': 8, 'u': 9}        
        
        # Or,

        hash = set("AEIOUaeiou")

        i = 0
        j = len(ch) - 1
        while i < j:
            if ch[i] not in hash:
                i += 1

            elif ch[j] not in hash:
                j -= 1

            else:
                ch[i], ch[j] = ch[j], ch[i]
                i += 1
                j -= 1

        return "".join(ch)
