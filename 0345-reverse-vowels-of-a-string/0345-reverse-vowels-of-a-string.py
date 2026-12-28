class Solution:
    def reverseVowels(self, s: str) -> str:
        
        arr1 = []

        for i in range(len(s)):
            if s[i] in "AEIOUaeiou":
                arr1.append(i)
        s = list(s)
        arr2 = arr1[::-1]

        for i in range(len(arr2)//2):
            s[arr1[i]], s[arr1[-(i+1)]] = s[arr1[-(i+1)]], s[arr1[i]]


        return "".join(s) 
