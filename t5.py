n = int(input("Введите количество взрослых: "))
m = int(input("Введите количество детей: "))

if n == 0 and m > 0:
    print("Поездка невозможна.")
elif n == 0 and m == 0:
    print("В автобусе нет пассажиров.")
else:
    min_cost = max(n, m)
    if m == 0:
        max_cost = n
    else:
        max_cost = n + m 

    print("Минимальная стоимость проезда:", min_cost, "руб.")
    print("Максимальная стоимость проезда:", max_cost, "руб.")