amount_pln = float(input("Podaj kwotę w PLN: "))
exchange_rate = 4.0  # Przykładowy kurs wymiany PLN na USD
amount_usd = amount_pln / exchange_rate
print(f"{amount_pln} PLN to {amount_usd:.2f} USD przy kursie {exchange_rate}.")