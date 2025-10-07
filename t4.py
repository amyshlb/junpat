n = int(input("Введите количество поездок: "))

a60 = n // 60
ost = n % 60

cost1 = (ost // 10) * 125 + (ost % 10) * 15
cost2 = 125 * ((ost + 9) // 10) 
cost3 = 440  

best = min(cost1, cost2, cost3)

if best == cost1:
    a10 = ost // 10
    a1 = ost % 10
elif best == cost2:
    a10 = (ost + 9) // 10
    a1 = 0
else:
    a60 += 1
    a10 = 0
    a1 = 0

print(a1, a10, a60)
