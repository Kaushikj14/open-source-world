class Solution:
    def firstOccurence(self,txt,pat):
        #code here
        s = len(pat)
        res = -1
        for i in range(0, len(txt)):
            if txt[i: i+s] == pat:
                res = i
                break
        return res
