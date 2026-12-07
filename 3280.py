class Solution:
    def convertDateToBinary(self, date: str) -> str:
        n = ""
        res = ""
        
        for i in range(len(date)):
            if date[i] != '-':
                n += date[i]
                
            if date[i] == '-' or i + 1 == len(date):
                num = int(n)
                bits = []
                while num > 0:
                    bits.append(str(num % 2))
                    num = num // 2
                ans = "".join(bits[::-1])
                n = ""
                
                if i + 1 != len(date):
                    res += ans + "-"
                else:
                    res += ans
                    
        return res
