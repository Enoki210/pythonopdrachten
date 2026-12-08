jaargetal = int(input("Voer een jaargetal in "))

if jaargetal % 4 == 0 and jaargetal % 100 != 0 or jaargetal % 400 == 0:
    print("Dit is een schrikkeljaar")
else:
    print("Dit is niet een schrikkeljaar")