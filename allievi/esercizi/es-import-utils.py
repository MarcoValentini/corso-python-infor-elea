# creare un file python nella vostra cartella di esercizio (non nel repo corso-python-infor-elea\allievi)

# copiare il file utils.py nella stessa cartella

# importare il modulo utils nel vostro file

# chiedere all'utente di inserire un testo (es: il titolo di un libro)

# normalizzare il testo inserito dall'utente:
# - formattandone la lettera iniziale in maiuscolo
# - rimuovendo gli spazi aggiunti prima, durante e dopo il testo
# - impedendo che venga lasciato il campo vuoto

# gestire l'errore di testo vuoto

# stampare il risultato

from utils import clean_text

while True:
	try:
		titolo = input("Inserire un titolo: ")
		titolo = clean_text(titolo).capitalize()
		print(titolo)
		break
	except ValueError as err:
		print(f"Input non valido: {err}")
		
		