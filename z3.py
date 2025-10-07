n = int(input("Введите число: "))

if n < 2:
    print("Число не является простым")
else:
    i = 2
    is_prime = True
    while i * i <= n:  
        if n % i == 0:
            is_prime = False
            break
        i += 1

    if is_prime:
        print("Число простое")
    else:
        print("Число не является простым")
