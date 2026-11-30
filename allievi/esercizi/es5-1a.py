# Scrivi un programma che utilizza le list comprehension per filtrare
# e trasformare una lista di numeri. Il programma deve:
#
# 1. Creare una lista con i numeri da 1 a 20
# 2. Utilizzare una list comprehension per creare una lista con solo
# i numeri pari dalla lista originale
# 3. Utilizzare una list comprehension per creare una lista con i quadrati
# di tutti i numeri dalla lista originale
# 4. Utilizzare una list comprehension per creare una lista con i quadrati
# dei numeri dispari maggiori di 10 dalla lista originale
# 5. Stampare tutte le liste create

numeri = [n for n in range(1, 21)]
numeri_pari = [numero for numero in numeri if numero % 2 == 0]
quadrati = [numero ** 2 for numero in numeri]
numeri_dispari = [d for d in numeri if d not in numeri_pari]
print(numeri_dispari)

print(numeri)
print(numeri_pari)
print(quadrati)
numeri_quadrati_dispari = [numero ** 2 for numero in numeri_dispari if numero > 10]

print("numeri: ", numeri)
print("numeri_pari: ", numeri_pari)
print("quadrati: ", quadrati)
print("numeri_quadrati_dispari: ", numeri_quadrati_dispari)


