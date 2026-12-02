class Solution(object):
    def getSum(self, a, b):
        return self.getSum((a ^ b) & 0xFFFFFFFF, ((a & b) << 1) & 0xFFFFFFFF) if b else (a if a <= 0x7FFFFFFF else ~(a ^ 0xFFFFFFFF))