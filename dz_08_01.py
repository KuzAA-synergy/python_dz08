# 01 Автомат с газировкой

volume = float(input("Введите объем газировки в литрах: "))
current_volume = volume * 1000

while current_volume >= 200:
    print("OK")
    current_volume -= 200
else:
    print("Error: lack of water!")