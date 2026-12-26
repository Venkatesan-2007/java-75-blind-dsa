class Solution(object):
    def getSum(self, a, b):
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF
        
        while b != 0:
            # XOR gives sum without carry; AND + shift gives the carry
            a, b = (a ^ b) & mask, ((a & b) << 1) & mask
            
        # If the 32nd bit is 1, convert back to a Python negative integer
        return a if a <= max_int else ~(a ^ mask)

        