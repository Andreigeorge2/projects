import random

def afisare_ghicire(gh):
    mesaj = "".join(gh)
    print(mesaj)

def verificare_litera(litera, cuvant):
    return litera in cuvant

def adaugare_litera(litera, gh, cuvant_corect):
    Lista_cuvant_corect = list(cuvant_corect)
    for poz in range(len(Lista_cuvant_corect)):
        if Lista_cuvant_corect[poz] == litera:
            gh[poz] = litera
    return gh

lista_cuvinte = ["python", "html", "css", "react", "calculator"]
cuvant_de_ghicit = random.choice(lista_cuvinte)

ghicire = ["_"] * len(cuvant_de_ghicit)
incercari = 7

while incercari > 0 and "_" in ghicire:
    afisare_ghicire(ghicire)
    print("Incercari ramase:", incercari)

    litera = input("Introdu o litera: ").lower()
    lista_cuvinte.append(litera)
    if len(litera) == 1:
        if verificare_litera(litera, cuvant_de_ghicit):
            adaugare_litera(litera, ghicire, cuvant_de_ghicit)
            print("Corect!")
        else:
            incercari -= 1
            print("Gresit!")
            print("Incercari ramase:", incercari)

afisare_ghicire(ghicire)
print("Cuvantul era:", cuvant_de_ghicit)

if "_" not in ghicire:
    print("Ai castigat")
else:
    print("Ai pierdut")

litere_incercate = set()
lit = input("Litera: ").strip().lower()
if lit in litere_incercate:
    print("Deja incercat")
else:
    litere_incercate.add(lit)

    print("toate incercate")


    litere_incercate = set()

    aflabet = set("abcdefghijklmnopqrstuvwxyz")

    litere_corect = {"a", "e",  "i",}

    neincercate = aflabet - litere_incercate
    print("neincercate:", len(neincercate))

    litere_gresite = litere_incercate - litere_corect
    print("gresite:", sorted(litere_gresite))