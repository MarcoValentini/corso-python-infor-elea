# Scrivi un programma che calcola il costo totale di una spedizione includendo il peso di
# più pacchi e opzioni aggiuntive. Il programma deve:
#
# 1. Definire un dizionario chiamato discount_codes contenente almeno 3 codici
# sconto con le rispettive percentuali (codice come chiave, sconto come valore).
# 2. Definire una funzione chiamata calculate_shipping_cost() per calcolare il costo
# totale e restituire il valore. La funzione deve accettare un numero variabile di
# pesi dei pacchi usando *args e opzioni aggiuntive usando **kwargs (ad esempio:
# insurance=5, express_delivery=10, discount_percentage=0).
# 3. La funzione deve calcolare il costo base moltiplicando ogni peso per 2 euro al
# kg, sommare eventuali costi aggiuntivi da **kwargs (insurance,
# express_delivery), e applicare un eventuale sconto percentuale se presente.
# 4. Chiedere all'utente quanti pacchi vuole spedire.
# 5. Per ogni pacco, chiedere il peso in kg.
# 6. Chiedere all'utente se vuole aggiungere l'assicurazione (sì/no). Se l'utente
# risponde "sì", richiedere il costo.
# 7. Chiedere all'utente se vuole la consegna express (sì/no). Se l'utente risponde
# "sì", richiedere il costo aggiuntivo.
# 8. Chiedere all'utente se ha un codice sconto (sì/no). Se l'utente risponde "sì",
# richiedere il codice. Verificare se il codice esiste nel dizionario discount_codes e
# utilizzare la percentuale corrispondente. Se il codice non è valido, informare
# l'utente e procedere senza sconto.
# 9. Chiamare la funzione passando i pesi come *args e le opzioni come **kwargs.
# 10.Stampare il risultato finale formattato con due cifre decimali.