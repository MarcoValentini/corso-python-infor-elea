# Scrivi un programma che utilizza le list comprehension per filtrare
# e trasformare una lista di numeri. Il programma deve:
#
# 1. Creare una lista con i numeri da 1 a 20
# 2. Utilizzare una dict comprehension per creare un dizionario con i numeri della lista
# per chiave e un dizionario annidato per valore, contenente due info: il tipo del numero
# (pari o dispari) e  il suo quadrato
# 3. Utilizzare una list comprehension per creare una lista con solo i numeri pari dal
# dizionario
# 4. Utilizzare una list comprehension per creare una lista con i quadrati
# di tutti i numeri dal dizionario
# 4. Utilizzare una list comprehension per creare una lista con i quadrati
# dei numeri dispari maggiori di 10 dal dizionario
# 5. Stampare tutte le liste create

numeri = [n for n in range(1,21)]

diz_numeri = {
    n: {
        "tipo": "pari" if n % 2 == 0 else "dispari",
        "quadrato": n ** 2
    } for n in numeri
}
# print(diz_numeri)

numeri_pari = [n for n, info in diz_numeri.items() if info["tipo"] == "pari"]
quadrati = [info["quadrato"] for info in diz_numeri.values()]
qdm10 = [info["quadrato"] for num, info in diz_numeri.items() if info["tipo"] == "dispari" and num > 10]

print("numeri_pari: ", numeri_pari)
print("quadrati: ", quadrati)
print("quadrati di numeri dispari maggiori di 10: ", qdm10)