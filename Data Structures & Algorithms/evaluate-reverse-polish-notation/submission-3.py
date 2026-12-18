class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        juggle = []
        for token in tokens:
            if token in {'+','-', '*', '/'}:
                op1 = juggle.pop()
                op2 = juggle.pop()
                if token == '+':
                    juggle.append(int(op1)+int(op2))
                if token == '-':
                    juggle.append(int(op2)-int(op1))
                if token == '*':
                    juggle.append(int(op1)*int(op2))
                if token == '/':
                    juggle.append(int(op2)/int(op1))
            else:
                juggle.append(int(token))
        return int(juggle.pop())
                
        