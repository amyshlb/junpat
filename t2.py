x = float(input("Введите x: "))
y = float(input("Введите y: "))

if x == 0 or y == 0:
    print("На оси")
elif x > 0 and y > 0:
    print("I четверть")
elif x < 0 and y > 0:
    print("II четверть")
elif x < 0 and y < 0:
    print("III четверть")
else:
    print("IV четверть")
