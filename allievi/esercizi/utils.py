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
    number_type=None,
    allow_negative=True,
    allow_zero=True,
    min_value=None,
    max_value=None,
):
    """Converte un input in numero e applica regole di validazione.

    Args:
        value: valore numerico o stringa da convertire.
        number_type: se None, la funzione rileva automaticamente il
                     tipo (int per input senza parte decimale; float
                     per input con parte decimale). Se specificato,
                     deve essere int o float.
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

    if number_type not in (None, int, float):
        raise TypeError("number_type deve essere None, int oppure float.")

    if isinstance(value, bool):
        raise ValueError("Un valore booleano non è un input numerico valido.")

    if isinstance(value, int):
        number = value
        detected_type = int

    elif isinstance(value, float):
        number = value
        detected_type = float

    elif isinstance(value, str):
        text = value.strip().replace("\u00a0", " ")

        # Rimuove separatori di migliaia non ambigui
        text = text.replace("'", "")
        text = text.replace("\u202f", "")
        text = text.replace(" ", "")

        if not text:
            raise ValueError("L'input numerico non può essere vuoto.")

        has_comma = "," in text
        has_dot = "." in text

        if has_comma and has_dot:
            if text.rfind(",") > text.rfind("."):
                # Formato italiano: 1.234,56
                text = text.replace(".", "").replace(",", ".")
                detected_type = float
            else:
                # Formato inglese: 1,234.56
                text = text.replace(",", "")
                detected_type = float

        elif has_comma:
            last_group = text.split(",")[-1]

            if len(last_group) == 3 and len(text.split(",")) > 1:
                # 1,234 -> intero con separatore migliaia
                text = text.replace(",", "")
                detected_type = int
            else:
                # 1,5 -> decimale
                text = text.replace(",", ".")
                detected_type = float

        elif has_dot:
            last_group = text.split(".")[-1]

            if len(last_group) == 3 and len(text.split(".")) > 1:
                # 1.234 -> intero con separatore migliaia
                text = text.replace(".", "")
                detected_type = int
            else:
                # 1.5 -> decimale
                detected_type = float

        else:
            # 42 -> intero
            detected_type = int

        target_type = number_type if number_type is not None else detected_type

        try:
            number = target_type(text)
        except ValueError as exc:
            raise ValueError(
                f"Impossibile convertire {value!r} in {target_type.__name__}."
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
