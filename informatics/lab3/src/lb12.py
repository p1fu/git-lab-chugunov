#31
#3.1

matrix = []
for i in range(10):
    row = [float(x) for x in input(f"строка {i+1}: ").split()]
    matrix.append(row)

for i in range(10):
    for i in range(10):
        if (i + 1) % 2 == 1:
            matrix[i] = sorted(matrix[i])
        else:
            matrix[i] = sorted(matrix[i], reverse=True)

for row in matrix:
    print(row)

#3.2

tests = [
    [[1, 2, 4], [2, 4, 8], [3, 6, 12], [4, 8, 16], [5, 10, 20], [6, 12, 24], [7, 14, 28]],   # без ошибок
    [[1, 2, 4], [2, 4, 8], [3, 6, 12], [4, 8, 16], [5, 10, 20], [6, 12, 24], [7, 14, 29]],   # ошибка в последней
    [[1, 2, 4], [2, 4, 8], [3, 6, 13], [4, 8, 16], [5, 10, 20], [6, 12, 24], [7, 14, 28]]    # ошибка в середине
]

def v1(m):
    s = 0
    for i, r in enumerate(m):
        if r[1]**2 != r[0]*r[2]: break
        s += sum(r)
    else:
        print("рассмотрен весь массив")
    print("сумма", s)

def v2(m):
    s, i, n = 0, 0, len(m)
    while i < n and m[i][1]**2 == m[i][0]*m[i][2]:
        s += sum(m[i]); i += 1
    if i == n: print("рассмотрен весь массив")
    print("сумма", s)

def v3(m):
    s, stop = 0, False
    for r in m:
        if stop: break
        if r[1]**2 != r[0]*r[2]: stop = True
        else: s += sum(r)
    if not stop: print("рассмотрен весь массив")
    print("сумма", s)

for t in tests:
    v1(t); v2(t); v3(t)

#3.3

n = int(input("Введите размерность n: "))
m = [[int(input()) for _ in range(n)] for _ in range(n)]

prod = 1
cnt = 0

for i in range(n):
    ok = True
    for j in range(n):
        prod *= m[i][j]
        if j > 0 and m[i][j - 1] < m[i][j]:
            ok = False
    if ok:
        cnt += 1

print(m)
print("произведение элементов ", prod)
print("число упорядоченных по невозрастанию строк ", cnt)
if cnt == 0:
    print("строк нет")

