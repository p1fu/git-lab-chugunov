#31
#2.1
import math

a = [int(x) for x in input("Введите элементы массива через пробел: ").split()]

sum_even = sum(a[::2])
sum_odd = sum(a[1::2])

if sum_even > sum_odd:
    print("чётные", sum_even, ">", sum_odd)
elif sum_even < sum_odd:
    print("нечетные", sum_odd, ">", sum_even)
else:
    print("равны", sum_even)

#2.2

a = float(input())
b = float(input())

r = [float(x) for x in input("радиусы:").split()]

count = 0
sum_circ = 0.0

for radius in r:
    if 2 * radius <= a and 2 * radius <= b:
        count += 1
        sum_circ += 2 * math.pi * radius

if count > 0:
    average = sum_circ / count
    print("кол-во помещающихся:", count)
    print("средн ариф длин окр:", average)
else:
    print("не помещается")

#2.3

a = [int(x) for x in input().split()]
c = [int(x) for x in input().split()]


max_val = max(a)
min_val = min(c)

sum_idx_a = 0
for i in range(len(a)):
    if a[i] == max_val:
        sum_idx_a += i

sum_idx_c = 0
for i in range(len(c)):
    if c[i] == min_val:
        sum_idx_c += i

print("сумма в A:", sum_idx_a)
print("сумма в C:", sum_idx_c)
print("общ сумма:", sum_idx_a + sum_idx_c)

#2.4

n = int(input("кол-во элементов "))
a = [float(x) for x in input("массив ").split()]
limit = float(input("величина "))

found = False
found_index = -1

for i in range(n):
    if a[i] * a[i] > limit:
        found = True
        found_index = i
        break

if found:
    print("элемент найден, номер ", found_index)
else:
    print("элементов не найдено")