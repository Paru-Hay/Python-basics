#Given are two integer variables a and b, and a boolean variable flag. This program is to check the status and return accordingly.
#Return True for the following cases:
# Either a or b (not both) is non-negative and the flag is false.
# Both a and b are negative and the flag is true.
# Otherwise, return False.
  

class Solution:
    def checkStatus(self, a, b, flag):
    
        if (a >= 0 and b < 0 and flag is False):
            return True
            
        if (a < 0 and b >= 0 and flag is False):
            return True
            
        if (a < 0 and b < 0 and flag is True):
            return True