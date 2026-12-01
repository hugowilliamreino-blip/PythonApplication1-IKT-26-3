print("*** Arvu numbrid ***") #Jutumärgid olid erinevad.
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #Lõpust oli üks sulg puudu.
        break
    except ValueError: #Koolon oli lõpust puudu.
        print("See ei ole täisarv")
if arv == 0: #On vaja kahte võrdusmärki, mitte ühte. 
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0 #Oli kaks võrdusmärki, aga on vaja ühte.
    b = arv
    while b > 0:
        number = b % 10
        summa =+ number
        kogus += 1
    b = b // 10
    print(f"Arvus on {kogus} numbrit") #Oli vaja lisada f ja sulud kogus ümber ning koma eemaldada.
    print(f"Numbrite summa: {summa}") #Oli vaja lisada f ja sulud summa ümber ning koma eemaldada.