class Solution(object):
    def reverseOnlyLetters(self, s):
        """
        :type s: str
        :rtype: str
        """
        ch = list(s)
        letters = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz")

        i = 0
        j = len(ch) - 1

        while i < j:
            if ch[i] not in letters:
                i += 1

            elif ch[j] not in letters:
                j -= 1

            else:
                ch[i], ch[j] = ch[j], ch[i]
                i += 1
                j -= 1

        return "".join(ch)
