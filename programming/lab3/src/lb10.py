#1

a = list(map(int, input().split()))
b = []
s = 0
for k in range(len(a)):
    s += a[k]
    b.append(s)
print(b)

#2

n1 = int(input())
n2 = int(input())
a = [[int(x) for x in input().split()] for i in range(n1)]
b = [[int(x) for x in input().split()] for i in range(n2)]

md = float('inf')
besta = bestb = None
for pa in a:
    for pb in b:
        d = ((pa[0] - pb[0]) ** 2 + (pa[1] - pb[1]) ** 2) ** 0.5
        if d < md:
            md, besta, bestb = d, pa, pb

print(md, besta, bestb)

#3

a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]
c = [int(x) for x in input().split()]

i = j = k = 0
d = []
na, nb, nc = len(a), len(b), len(c)

while i < na or j < nb or k < nc:
    va = a[i] if i < na else float('-inf')
    vb = b[j] if j < nb else float('-inf')
    vc = c[k] if k < nc else float('-inf')
    if va >= vb and va >= vc:
        d.append(va); i += 1
    elif vb >= vc:
        d.append(vb); j += 1
    else:
        d.append(vc); k += 1

print(d)