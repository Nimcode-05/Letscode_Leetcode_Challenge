class Solution:
  #Iterative solution - time=O(n),spaceO(1)
    def reverseString(self, s: list[str]) -> None:
        l,r=0,len(s)-1
        while l<r:
            s[l],s[r]=s[r],s[l]
            l=l+1
            r=r-1

#using stack - this take up space - time and space complexity O(n)
def reverseString(self, s: list[str]) -> None:
      stack=[]
      for i in s:
        stack.append(i)
      k=0
      while stack:
        s[k]=stack.pop()   

#built in reverse function - time O(n) and space O(1)
def reverseString(self, s: list[str]) -> None:
  s.reverse()
