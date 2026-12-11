class Solution:
    def calPoints(self, operations: List[str]) -> int:
        n=len(operations)
        r=[]
        for i in range(n):
            if operations[i]=='+':
                r.append(r[-1]+r[-2])
            
            elif operations[i]=='D':
                r.append(2*r[-1])
            
            elif operations[i]=='C':
                r.pop(-1)
            
            else:
                r.append(int(operations[i]))

        return sum(r)