
grid = list(map(list,[line for line in open(0).read().strip().split("\n")]))

M,N = len(grid),len(grid[0])

res = 0
for k in range(1,min(N,M)):
    for r in range(M-k):
        for c in range(N-k):
            res+=grid[r][c]==grid[r+k][c]==grid[r][c+k]==grid[r+k][c+k]=="#"

print(res)
