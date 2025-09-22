a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))
print("Выберите операцию:")
print("1 — Сложение (+)")
print("2 — Вычитание (-)")
print("3 — Умножение (*)")
print("4 — Деление (/)")
print("5 — Целочисленное деление a // b")
print("6 — Остаток от деления a % b")
print("7 — Возведение в степень a  b")
print("8 — Равно? (==)")
print("9 — Не равно? (!=)")
print("10 — Больше? (>)")
print("11 — Меньше? (<)")
print("12 — Больше или равно? (>=)")
print("13 — Меньше или равно? (<=)")
print("14 — Логическое И: (a > 0) and (b > 0)")
print("15 — Логическое ИЛИ: (a > 0) or (b > 0)")
print("16 — Логическое НЕ для a: not (a > 0)")
print("17 — Логическое НЕ для b: not (b > 0)")
choice = input("Ваш выбор: ")
if choice == '1':
    print(f"{a} + {b} = {a + b}")
elif choice == '2':
    print(f"{a} - {b} = {a - b}")
elif choice == '3':
    print(f"{a} * {b} = {a * b}")
elif choice == '4':
    if b != 0:
        print(f"{a} / {b} = {a / b}")
    else:
        print("Ошибка: деление на ноль")
elif choice == '5':
    if b != 0:
        print(f"{a} // {b} = {a // b} (целая часть от деления)")
    else:
        print("Ошибка: деление на ноль")
elif choice == '6':
    if b != 0:
        print(f"{a} % {b} = {a % b} (остаток от деления)")
    else:
        print("Ошибка: деление на ноль")
elif choice == '7':
    print(f"{a}  {b} = {a ** b} (возведение в степень)")
elif choice == '8':
    result = a == b
    print(f"{a} == {b} {'Да' if result else 'Нет'}")
elif choice == '9':
    result = a != b
    print(f"{a} != {b} {'Да' if result else 'Нет'}")
elif choice == '10':
    result = a > b
    print(f"{a} > {b} {'Да' if result else 'Нет'}")
elif choice == '11':
    result = a < b
    print(f"{a} < {b} {'Да' if result else 'Нет'}")
elif choice == '12':
    result = a >= b
    print(f"{a} >= {b} {'Да' if result else 'Нет'}")
elif choice == '13':
    result = a <= b
    print(f"{a} <= {b} {'Да' if result else 'Нет'}")
elif choice == '14':
    result = (a > 0) and (b > 0)
    print(f"({a} > 0) and ({b} > 0) {'Да' if result else 'Нет'}")
elif choice == '15':
    result = (a > 0) or (b > 0)
    print(f"({a} > 0) or ({b} > 0) {'Да' if result else 'Нет'}")
elif choice == '16':
    result = not (a > 0)
    print(f"not ({a} > 0) {'Да' if result else 'Нет'}")
elif choice == '17':
    result = not (b > 0)
    print(f"not ({b} > 0) {'Да' if result else 'Нет'}")
else:
    print("Неверный ввод. Пожалуйста, выберите число от 1 до 17.")