
grid = list(map(list,[line for line in open(0).read().strip().split("\n")]))

M,N = len(grid),len(grid[0])

res=set()

for r1 in range(M):
    for c1 in range(N):
        for r2 in range(M):
            for c2 in range(N):
                if (r1,c1)==(r2,c2): continue
                dr , dc = r2-r1,c2-c1
                try:
                    if 0<=r1+dc<M and 0<=c1-dr<N and 0<=r2+dc<M and 0<=c2-dr<N and grid[r1][c1]==grid[r2][c2]==grid[r1+dc][c1-dr]==grid[r2+dc][c2-dr]=="#":
                        res.add(tuple(sorted([(r1,c1),(r2,c2),(r1+dc,c1-dr),(r2+dc,c2-dr)])))
                except:
                    continue

print(len(res))
