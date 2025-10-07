import random

secret = random.randint(1, 100)  
guess = 0  

while guess != secret:
    guess = int(input("Введите число от 1 до 100: "))
    if guess < secret:
        print("Загаданное число больше")
    elif guess > secret:
        print("Загаданное число меньше")

print("Поздравляю! Вы угадали число:", secret)
