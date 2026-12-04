#1. Ostunimekiri
#Loo list ['piim', 'leib', 'või'].
#Lisa lõppu juust, algusesse munad, eemalda või. Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.

#2. Hinded
#Antud on hinnete list. Väljasta hinnete arv, keskmine (kaks komakohta), parim ja halvim hinne ning mitu viit on.

#3. Nädalapäev
#Salvesta nädalapäevade nimed listi.
#Küsi number 1–7 ja väljasta vastav päev ilma if…elif-ahelata, kasutades indeksit. Kontrolli, et number oleks õiges vahemikus.

#4. Viis arvu
#Küsi kasutajalt 5 arvu ja salvesta need listi. Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.

from random import *

arvud=[] #Tühi list
for i in range(5):
    while True:
        try:
            arv=int(input(f"Sisesta {i+1}. arv: "))
            arvud.append(arv)
            break
        except ValueError:
            print("Palun sisesta korrektne number.")
print("Sisesta järjekorras:\n", arvud)
print("Tagurbidi:\n", arvud[::-1]) #arvud.reverse()
print("Kasvavalt sorteerituna:\n", sorted(arvud))
print("Kahanevalt sorteerituna:\n", sorted(arvud, reverse=True))

#5. Paaris ja paaritu
#Loo 10 juhusliku arvuga list (1–100). Jaga arvud kahte uude listi: paarisarvud ja paaritud arvud. Väljasta mõlemad listid ja nende pikkused.

arvud=[]
paaris_arvud=[]
paaritud_arvud=[]
for i in range(10):
    arv=randint(1, 100)
    arvud.append(arv)
    if arv % 2 == 0:
        paaris_arvud.append(arv)
    else:
        paaritud_arvud.append(arv)
print("Paarisarvud:", paaris_arvud, "kogus:", len(paaris_arvud))
print("Paaritud arvud: ", paaritud_arvud)
print("Paaritud arvude arv:", len(paaritud_arvud))

#6. Pikim sõna
#Küsi lause. Väljasta sõnade arv, pikim sõna ja sõnad tähestiku järjekorras.

lause = input("Sisesta lause: ")
sõnad = lause.split() #split() jagab lause sõnadeks, eraldades tühikud
print("Sõnade arv:", len(sõnad))
print("Pikim sõna:", max(sõnad, key=len))
print("Sõnad tähestiku järjekorras: ", sorted(sõnad))

#7. Kordused välja
#Antud on list, kus mõned arvud korduvad. Loo uus list, kus iga arv on ainult üks kord ja järjekord on sama mis algses listis.

kordused=[]
for arv in arvud:
    if arv not in kordused:
        kordused.append(arv)
print("Kordused:", kordused)

#8. Loto
#Arvuti valib 6 erinevat juhuslikku arvu vahemikus 1–49. Kasutaja sisestab 6 arvu. 
#Väljasta, millised arvud langesid kokku ja mitu neid oli.

numbrid=[]
for i in range(6):
    while True:
        arv=randint(1, 49)
        if arv not in numbrid:
            numbrid.append(arv)
            break
print("Arvuti valis järgmised numbrid:", numbrid)
kasutaja_numbrid=[]
for i in range(6):
    while True:
        try:
            arv=int(input(f"Sisesta {i+1}. number (1-49): "))
            if 1 <= arv <= 49 and arv not in kasutaja_numbrid:
                kasutaja_numbrid.append(arv)
                break
            else:
                print("Palun sisesta korrektne number, mis ei kordu.")
        except ValueError:
            print("Palun sisesta korrektne number.")
print("Kasutaja valis järgmised numbrid:", kasutaja_numbrid)
kokkuvõte=set(numbrid) & set(kasutaja_numbrid) #Mõlemas listis olevad arvud
print("Kokku langesid järgmised numbrid kokku:", list(kokkuvõte))
