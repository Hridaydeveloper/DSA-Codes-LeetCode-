class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stack = []
        for ch in tokens:
            if ch in '+-*/':
                last = stack.pop()
                second_last = stack.pop()

                if ch == '+':
                    stack.append(second_last + last)

                elif ch == '-':
                    stack.append(second_last - last)

                elif ch == '*':
                    stack.append(second_last * last)

                elif ch == '/':
                    stack.append(int(float(second_last) / last))

            else:
                stack.append(int(ch))

        return stack[0]
