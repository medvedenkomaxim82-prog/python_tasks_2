total = 0

for i in range(1, 101):
    if i % 2 != 0:     # непарне число
        total += i

print("Сума всіх непарних чисел від 1 до 100 =", total)
