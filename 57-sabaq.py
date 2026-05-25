import random
adamlar = ["Adil", "Asad", "Nurgul", "Beksultan", "Dastan", "Dina", "Erlan", "Gulnara", "Temur", "Kayrat"]
for adam in adamlar:
    ball = random.randint(1, 100)
    print(f"{adam} {ball} ball aldi.")
    if ball == 100:
        print("Ottiniz!")
    elif ball == 40:
        print("otpediniz!")