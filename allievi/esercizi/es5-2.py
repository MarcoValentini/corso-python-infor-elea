# Scrivi un programma che analizza i voti degli studenti e crea dizionari
# di statistiche utilizzando dictionary comprehension. Il programma deve:
#
# 1. Creare un dizionario con i nomi degli studenti come chiavi e liste
# di voti come valori (almeno 5 studenti con 3-4 voti ciascuno)
# 2. Utilizzare dictionary comprehension per creare un dizionario con
# le medie dei voti di ogni studente
# 3. Utilizzare dictionary comprehension per creare un dizionario che
# contiene solo gli studenti con media superiore a 6.0
# 4. Utilizzare dictionary comprehension annidata per creare un dizionario
# dove ogni studente ha un dizionario con 'media', 'voto_max' e 'voto_min'
# 5. Stampare tutti i risultati in modo formattato

studenti = {
    "Simone": [5.5, 7, 6.5, 8],
    "Alessio": [5, 6, 7, 8], 
    "Ahmad": [2, 4, 8, 5.5],
    "Emma": [7, 6.5, 9, 7.5]
}
media_studenti = {nome: sum(voti) / len(voti) for nome, voti in studenti.items()}
studenti_suffi = {nome: media for nome, media in media_studenti.items() if media >= 6}

print("studenti: ", studenti)
print("voto medio degli studenti: ", media_studenti)
print("studenti con media sufficiente:", studenti_suffi)