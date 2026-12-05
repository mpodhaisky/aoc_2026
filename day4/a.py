
def check(line,k):
    groups = []
    for i in range(0,len(line),k):
        groups.append("")
        for j in range(k):
            groups[-1]+="?" if i+j >=len(line) else line[i+j]


    for row in zip(*groups):
        if not (len(set(row))==1 or (len(set(row))==2 and "?" in row)):
            return False
    return True


res = 0
for line in open(0).read().strip().split("\n"):
    if not line: continue
    
    for k in range(1,len(line)+1):
        if check(line,k):
            res+=k
            break



print(res)
