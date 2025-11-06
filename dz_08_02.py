# 02 Счетчик бракованных батончиков

good_count = 0
bad_count = 0

mass = int(input("Введите массу батончика: "))

while mass != 0:
    if 40 <= mass <= 50:
        good_count += 1
        print("GOOD")
    else:
        bad_count += 1
        print("BAD")
    mass = int(input("Введите следующую массу батончика: "))

if good_count + bad_count > 0:
    defect_rate = round(bad_count / (good_count + bad_count), 2)
    print(defect_rate)