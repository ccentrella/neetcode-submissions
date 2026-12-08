class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        # If token is operand, add to stack
        # Otherwise, use operator on items from stack

        for token in tokens:
            if token in ["+", "-", "*", "/"]:
                operand_1 = stack.pop()
                operand_2 = stack.pop()

                result = self.calc(int(operand_1), int(operand_2), token)
                stack.append(result)
            else:
                stack.append(token)

        return int(stack[-1]) if stack else 0

    def calc(self, operand_1, operand_2, operator):
        match operator:
            case "+":
                return operand_2 + operand_1
            case "-":
                return operand_2 - operand_1
            case "*":
                return operand_2 * operand_1
            case "/":
                # We muse use int() here instead of //, so negative numbers don't round to -1
                return int(operand_2 / operand_1) if operand_1 != 0 else 0