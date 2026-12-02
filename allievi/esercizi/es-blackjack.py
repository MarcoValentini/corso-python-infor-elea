# Blackjack per due giocatori
#
# Crea un mazzo da 52 carte (valori 2…10, J, Q, K, A, ognuno ripetuto 4 volte) e mescolalo.
# Ogni giocatore riceve 2 carte iniziali, tolte dal mazzo. Le carte pescate non tornano nel mazzo.
# Durante il suo turno, il giocatore vede la mano e il totale.
# Il programma gli chiede Si | No per pescare un'altra carta.
# I valori sono: carte numeriche = il loro numero, J, Q, K = 10, A = 11 oppure 1 (se con 11 si supera 21).
# Il turno finisce se il giocatore risponde No, supera 21 (sballa) o fa esattamente 21.
# Vince chi ha il totale più alto senza superare 21.
#
# Quando entrambi hanno finito:
# 1. stampa un riepilogo della mano e il vincitore.
# 2. chiedi se si vuol giocare un'altra mano
#
# Concetti che eserciti: liste/set, cicli while, funzioni, input(), condizioni if/elif, modulo random.
#
# Esempio di output atteso
#
# --- Turno di Giocatore 1 ---
# Mano: ['7', 'K'] -> totale 17
# Vuoi pescare una carta? (Si | No): No

