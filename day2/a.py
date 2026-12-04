S = "roygbv"
res=cur=0
for c in input():
    cur=(cur +1)%6
    res+=1
    while S[cur]!=c:
        cur=(cur +1)%6
        res+=1
print(res)
