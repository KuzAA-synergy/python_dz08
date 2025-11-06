# 04 Счетчик счастливых чисел Тома

start = int(input("Введите начальное число диапазона: "))
end = int(input("Введите конечное число диапазона: "))

count = 0
#count = sum(1 for n in range(start, end + 1) if n % 77 == 0)
for n in range(start, end + 1):
    if n % 77 == 0:
        if n != 0:
            count += 1
print(count)