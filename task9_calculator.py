number1 = float(input("Podaj pierwszą liczbę: "))
number2 = float(input("Podaj drugą liczbę: "))
operation = input("Wybierz operację (+, -, *, /): ")

if operation == "+":
    result = number1 + number2
    print(f"Wynik: {number1} + {number2} = {result}")

elif operation == "-":
    result = number1 - number2
    print(f"Wynik: {number1} - {number2} = {result}")

elif operation == "*":
    result = number1 * number2
    print(f"Wynik: {number1} * {number2} = {result}")

elif operation == "/":
    if number2 != 0:
        result = number1 / number2
        print(f"Wynik: {number1} / {number2} = {result}")
    else:
        print("Błąd: Nie można dzielić przez zero.")

else:
    print("Błąd: Nieznana operacja.")