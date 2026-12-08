# Kivi, paber, käärid
import random

# Mängijate nimed ja punktid
nimed = []
punktid = []

# Mängurežiimi valimine
print("1 - Inimene vs robot")
print("2 - Kaks inimest")

valik = input("Vali mängurežiim (1 või 2): ")

if valik == "1":
    nimi1 = input("Sisesta oma nimi: ")
    nimi2 = "Robot"
elif valik == "2":
    nimi1 = input("Esimese mängija nimi: ")
    nimi2 = input("Teise mängija nimi: ")
else:
    print("Vale valik!")
    exit()

# Salvestame mängijate nimed ja punktid loenditesse
nimed.append(nimi1)
nimed.append(nimi2)

punktid.append(0)
punktid.append(0)

valikud = ["kivi", "paber", "käärid"]

# Mäng kestab kuni keegi saab 3 punkti
while punktid[0] < 3 and punktid[1] < 3:

    print("\n UUS VOOR ")
    print("Vali: kivi, paber või käärid")
    print("Mängu lõpetamiseks kirjuta 'lõpeta'.")

    # Esimese mängija valikud
    valik1 = input(nimi1 + ": ").lower()

    if valik1 == "lõpeta":
        print("Mäng lõpetati!")
        break

    if valik1 not in valikud:
        print("Vale valik! Proovi uuesti.")
        continue

    # Teise mängija valik
    if valik == "1":
        valik2 = random.choice(valikud)
        print("Robot valis:", valik2)
    else:
        valik2 = input(nimi2 + ": ").lower()

        if valik2 not in valikud:
            print("Vale valik! Vooru ei arvestata.")
            continue

    # Võitja selgitamine
    if valik1 == valik2:
        print("Viik! Keegi punkti ei saa.")

    elif valik1 == "kivi" and valik2 == "käärid":
        print(nimi1, "võitis vooru!")
        punktid[0] += 1

    elif valik1 == "paber" and valik2 == "kivi":
        print(nimi1, "võitis vooru!")
        punktid[0] += 1

    elif valik1 == "käärid" and valik2 == "paber":
    
        print(nimi1, "võitis vooru!")
        punktid[0] += 1

    else:
        print(nimi2, "võitis vooru!")
        punktid[1] += 1

    # Punktide kuvamine pärast iga vooru
    print("\n TULEMUSED ")
    for i in range(2):
        print(nimed[i], "-", punktid[i], "punkti")

# Mängu lõpptulemus
print("\n MÄNGU LÕPP ")

if punktid[0] == 3:
    print("Mängu võitis", nimi1, "!")
elif punktid[1] == 3:
    print("Mängu võitis", nimi2, "!")
else:
    print("Mäng lõpetati kasutaja soovil.")

print("\nLõplikud punktid:")
for i in range(2):
    print(nimed[i], "-", punktid[i], "punkti")