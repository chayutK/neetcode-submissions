class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pair = {"(":")","{":"}","[":"]"}
        for i in s:
            print(i,pair, i in pair)
            if i in pair:
                stack.append(i)
            else:
                if len(stack) == 0:
                    return False
                j = stack.pop()
                if pair[j] != i:
                    return False
    
        if len(stack) != 0:
            return False
        return True
                