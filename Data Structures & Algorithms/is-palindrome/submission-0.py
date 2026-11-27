class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.replace(" ","")
        left=0
        right=len(s)-1
        s=s.lower()
        while left<right:
            if(not s[left].isalnum()):
                left=left+1
            elif(not s[right].isalnum()):
                right=right-1
            elif(s[left]!=s[right]):
                return False
            else:
                right=right-1
                left=left+1
        return True
                
                