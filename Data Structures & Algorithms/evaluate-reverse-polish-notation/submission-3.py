class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = set(["+","-","*","/"])
        for i in tokens:
            if i in operators:
                b = int(stack.pop())
                a = int(stack.pop())
                val = 0
                match i:
                    case "+":
                        val = a+b
                    case "-":
                        val = a-b
                    case "*":
                        val = a*b
                    case "/":
                        val = a/b
                stack.append(val)
            else:
                stack.append(i)
        return int(stack[0])
                    