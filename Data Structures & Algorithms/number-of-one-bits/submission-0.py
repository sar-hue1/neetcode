class Solution:
    def hammingWeight(self, n: int) -> int:
        res=""
        count=0
        while n>0:
            if n%2==1:
                res+="1"
            else:
                res+="0"
            n=n//2
        res=res[::-1]
        for i in range(0,len(res)):
            if res[i]=="1":
                count+=1
            i+=1
        return count


        