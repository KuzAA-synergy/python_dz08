# 05 Квадраты в диапазоне

start = int(input("Введите начало диапазона: "))
end = int(input("Введите конец диапазона: "))

min_root = 0 if start < 0 else int(start**0.5)
max_root = int(end**0.5)

for i in range(min_root, max_root+1):
    square = i*i
    if start <= square <= end:
        print(square)
