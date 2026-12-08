prijs = int(input("Voer een prijs in"))
islid = input("Ben je een lid van onze winkel? (ja/nee) ")

if islid == "ja":
    print("Je moet in totaal betalen (10% korting): ")
    print(prijs / 1.10)
if islid == "nee":
    print("Je moet in totaal betalen: ")
    print(prijs)