from collections import Counter

S = "roygbv"
f = Counter(input()) 
cur=res=0

while f:
    nxt=cur
    while S[nxt] not in f:
        nxt = (nxt-1)%6


    f[S[nxt]]-=1
    if not f[S[nxt]]:
        del f[S[nxt]]

    res += (nxt-cur)%6 if cur!=nxt else 6
    cur = nxt

print(res)
