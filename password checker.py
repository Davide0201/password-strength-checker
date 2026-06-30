"""
Password Strength Checker
--------------------------
Script per analizzare la robustezza di una password secondo criteri
di sicurezza standard, e fornire suggerimenti concreti per migliorarla.

Autore: Davide Puppin
Contesto: progetto personale per approfondire i concetti base di
cybersecurity legati alla sicurezza delle credenziali.
"""

import re

# Lista ridotta di password comuni/deboli da evitare (esempio dimostrativo)
PASSWORD_COMUNI = [
    "password", "123456", "123456789", "qwerty", "admin",
    "12345678", "111111", "abc123", "password1", "iloveyou"
]


def controlla_lunghezza(password: str) -> dict:
    """Controlla se la password ha una lunghezza adeguata."""
    lunghezza = len(password)
    if lunghezza < 8:
        return {"ok": False, "messaggio": "Troppo corta: usa almeno 8 caratteri (meglio 12+)."}
    elif lunghezza < 12:
        return {"ok": True, "messaggio": "Lunghezza accettabile, ma 12+ caratteri sarebbe più sicuro."}
    else:
        return {"ok": True, "messaggio": "Ottima lunghezza."}


def controlla_maiuscole_minuscole(password: str) -> dict:
    """Controlla la presenza di lettere maiuscole e minuscole."""
    ha_maiuscole = bool(re.search(r"[A-Z]", password))
    ha_minuscole = bool(re.search(r"[a-z]", password))
    if ha_maiuscole and ha_minuscole:
        return {"ok": True, "messaggio": "Buon mix di maiuscole e minuscole."}
    return {"ok": False, "messaggio": "Aggiungi sia lettere maiuscole che minuscole."}


def controlla_numeri(password: str) -> dict:
    """Controlla la presenza di numeri."""
    ha_numeri = bool(re.search(r"[0-9]", password))
    if ha_numeri:
        return {"ok": True, "messaggio": "Contiene numeri."}
    return {"ok": False, "messaggio": "Aggiungi almeno un numero."}


def controlla_caratteri_speciali(password: str) -> dict:
    """Controlla la presenza di caratteri speciali."""
    ha_speciali = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=]", password))
    if ha_speciali:
        return {"ok": True, "messaggio": "Contiene caratteri speciali."}
    return {"ok": False, "messaggio": "Aggiungi almeno un carattere speciale (es. ! @ # $ %)."}


def controlla_password_comune(password: str) -> dict:
    """Controlla se la password è in una lista di password comuni/deboli."""
    if password.lower() in PASSWORD_COMUNI:
        return {"ok": False, "messaggio": "Questa è una delle password più usate al mondo: evitala assolutamente."}
    return {"ok": True, "messaggio": "Non è tra le password più comuni."}


def calcola_punteggio(risultati: list) -> int:
    """Calcola un punteggio da 0 a 5 in base ai controlli superati."""
    return sum(1 for r in risultati if r["ok"])


def analizza_password(password: str):
    """Esegue tutti i controlli su una password e stampa un report leggibile."""
    controlli = [
        controlla_lunghezza(password),
        controlla_maiuscole_minuscole(password),
        controlla_numeri(password),
        controlla_caratteri_speciali(password),
        controlla_password_comune(password),
    ]

    punteggio = calcola_punteggio(controlli)

    print(f"\nAnalisi password: {'*' * len(password)}")
    print(f"Punteggio di sicurezza: {punteggio}/5\n")

    for controllo in controlli:
        simbolo = "✅" if controllo["ok"] else "⚠️ "
        print(f"{simbolo} {controllo['messaggio']}")

    if punteggio == 5:
        livello = "Eccellente"
    elif punteggio >= 3:
        livello = "Buona, ma migliorabile"
    else:
        livello = "Debole: rischio di violazione elevato"

    print(f"\nLivello complessivo: {livello}\n")


if __name__ == "__main__":
    # Esempi di test, sostituibili con un input() per uso interattivo
    esempi = ["password", "Sole2024", "Tr0pic@l_Sunset!2026"]

    for esempio in esempi:
        analizza_password(esempio)
        print("-" * 50)
