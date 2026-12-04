def clean_text(
    value,  # argomento posizionale obbligatorio
    *,  # da qui in poi argomenti keyword-only con valore di default, e quindi opzionali
    strip=True,
    collapse_spaces=True,
    allow_empty=False,
):
    """Normalizza un input testuale e restituisce una stringa valida.

    Args:
        value: valore da trattare; viene convertito in stringa.
        strip: rimuove spazi iniziali e finali.
        collapse_spaces: riduce spazi, tab e ritorni a capo multipli a uno spazio.
        allow_empty: se False, solleva ValueError per stringa vuota.

    Returns:
        La stringa normalizzata.

    Raises:
        TypeError: se value non è convertibile in stringa.
        ValueError: se il risultato è vuoto e allow_empty è False.
    """
    if value is None:
        text = ""
    else:
        try:
            text = str(value)
        except Exception as exc:
            raise TypeError(
                f"Impossibile convertire {value!r} in stringa."
            ) from exc

    if strip:
        text = text.strip()

    if collapse_spaces:
        text = " ".join(text.split())

    if not text and not allow_empty:
        raise ValueError("L'input testuale non può essere vuoto.")

    return text


def parse_number(
    value,
    *,
    number_type=float,
    allow_negative=True,
    allow_zero=True,
    min_value=None,
    max_value=None,
):
    """Converte un input in numero e applica regole di validazione.

    Args:
        value: valore numerico o stringa da convertire.
        number_type: tipo desiderato, normalmente int o float.
        allow_negative: se False, rifiuta i valori negativi.
        allow_zero: se False, rifiuta lo zero.
        min_value: valore minimo consentito.
        max_value: valore massimo consentito.

    Returns:
        Il numero convertito nel tipo richiesto.

    Raises:
        TypeError: se number_type non è int o float.
        ValueError: per conversione non valida o vincoli non rispettati.
    """
    if number_type not in (int, float):
        raise TypeError("number_type deve essere int oppure float.")

    if isinstance(value, bool):
        raise ValueError("Un valore booleano non è un input numerico valido.")

    if isinstance(value, (int, float)):
        number = value

    elif isinstance(value, str):
        text = value.strip().replace("\u00a0", " ")

        # Rimuove separatori di migliaia non ambigui:
        # apostrofo, spazio e spazio non divisibile.
        text = text.replace("'", "")
        text = text.replace("\u202f", "")
        text = text.replace(" ", "")

        if number_type is int:
            # Per gli interi, punto e virgola sono trattati come separatori
            # di migliaia; vengono quindi rimossi.
            text = text.replace(".", "").replace(",", "")

        else:
            # Gestione dei formati decimali per i float.
            if "," in text and "." in text:
                # Formato italiano: 1.234,56
                if text.rfind(",") > text.rfind("."):
                    text = text.replace(".", "").replace(",", ".")

                # Formato inglese: 1,234.56
                else:
                    text = text.replace(",", "")

            elif "," in text:
                decimal_part = text.split(",")[-1]

                # 1,234 -> 1234 (separatore migliaia)
                if len(decimal_part) == 3 and len(text.split(",")) > 1:
                    text = text.replace(",", "")

                # 1,5 -> 1.5 (separatore decimale)
                else:
                    text = text.replace(",", ".")

            elif "." in text:
                decimal_part = text.split(".")[-1]

                # 1.234 -> 1234 (separatore migliaia)
                if len(decimal_part) == 3 and len(text.split(".")) > 1:
                    text = text.replace(".", "")

        try:
            number = number_type(text)
        except ValueError as exc:
            raise ValueError(
                f"Impossibile convertire {value!r} in {number_type.__name__}."
            ) from exc

    else:
        raise ValueError(
            f"Tipo di input non supportato: {type(value).__name__}."
        )

    if not allow_negative and number < 0:
        raise ValueError("Il valore non può essere negativo.")

    if not allow_zero and number == 0:
        raise ValueError("Il valore non può essere zero.")

    if min_value is not None and number < min_value:
        raise ValueError(
            f"Il valore deve essere maggiore o uguale a {min_value}."
        )

    if max_value is not None and number > max_value:
        raise ValueError(
            f"Il valore deve essere minore o uguale a {max_value}."
        )

    return number


def media(*valori):
    """Media dei valori ricevuti."""
    return sum(valori) / len(valori)
