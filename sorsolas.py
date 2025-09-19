import random

nevek = ["Anna","Béla","Sanyi","Ármin","István","Kata"]

#Megszámolja, melyik név hányszor szerepel, és eltárolja
szamlalo = {nev: 0 for nev in nevek}

for i  in range(10):
  valasztott = random.choice(nevek)
  print("kihúzottnév: ", valasztott)
  szamlalo[valasztott] += 1

#Maximum érték
max_ertek = max(szamlalo.values())

#Megnézzük, hogy hány név érte el a maximumot
nyertesek = [nev for nev, szam in szamlalo.items() if szam == max_ertek]

print("Eredmények: ", szamlalo)

if len(nyertesek) == 1:
  print("A nyertes: ", nyertesek[0])
else:
  print("Döntetlen! A legtöbbször húzott nevek: ", nyertesek)
