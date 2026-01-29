height = int(input("Podaj swój wzrost (w cm): "))

if height >= 160:
    print("Masz odpowiedni wzrost i możesz sam wejść do parku rozrywki.")  

elif height >= 120:
    
    is_with_adult = input("Czy jesteś z opiekunem dorosłym? (tak/nie): ").strip().lower()
    if is_with_adult == "tak":
        print("Możesz wejść do parku rozrywki pod opieką dorosłego.")   
    else:
        print("Niestety, nie możesz wejść do parku rozrywki bez opiekuna dorosłego.")

else:
    print("Jesteś za mały, żeby wejść do parku rozrywki.")