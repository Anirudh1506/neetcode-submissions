class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s)
        i, j = 0, n-1
        while i < j:
            print(s[i], s[j], s[i].isalnum(), s[j].isalnum())
            flag=1
            if not s[i].isalnum():
                i+=1
                flag=0
            if not s[j].isalnum():
                j-=1
                flag=0
            if not flag:
                continue
            s_i=s[i].lower()
            s_j=s[j].lower()
            if s_i!= s_j:
                return False
            i+=1
            j-=1
        return True