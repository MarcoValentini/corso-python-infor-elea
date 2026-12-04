# 1)
# - Creare un file python nella vostra cartella di esercizi;
#   (non nel repo corso-python-infor-elea\allievi)
# - copiare il file utils.py nella stessa cartella;
# - importare il modulo utils nel vostro file.
#
# 2)
# - Chiedere all'utente di inserire un testo formato da più parole;
# - normalizzare il testo inserito dall'utente
#   formattandone la lettera iniziale in maiuscolo,
#   rimuovendo gli eventuali spazi aggiunti prima e dopo il testo,
#   rimuovendo gli eventuali spazi multipli inseriti tra le parole
#   e impedendo che venga lasciato il campo vuoto;
# - gestire l'errore di testo vuoto;
# - stampare il risultato.
#
# 3)
# - Chiedere all'utente di inserire un numero;
# - normalizzare il testo inserito dall'utente
#   rimuovendo gli spazi aggiunti prima e dopo il numero
#   e impedendo che venga lasciato il campo vuoto;
# - verificare che un numero decimale espresso con la virgola venga
#   convertito in un numero decimale con il punto
# - gestire l'errore di testo vuoto;
# - stampare il risultato.

from utils import clean_text, parse_number

# while True:
# 	try:
# 		titolo = input("Inserire un titolo: ")
# 		titolo = clean_text(titolo).capitalize()
# 		print(titolo)
# 		break
# 	except ValueError as err:
# 		print(f"Input non valido: {err}")

while True:
	try:
		prezzo = input("Inserire un prezzo: ")
		prezzo = parse_number(prezzo)
		print(prezzo)
		break
	except ValueError as err:
		print(f"Input non valido: {err}")
