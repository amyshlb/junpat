login = input("Введите логин: ")
password = input("Введите пароль: ")
age = int(input("Введите возраст: "))

correct_login = "student"
correct_password = "python123"

if login == correct_login and password == correct_password and age >= 18:
    print("Доступ разрешен")
else:
    print("Доступ запрещен")
