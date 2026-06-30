password-strength-checker
Script Python che analizza la robustezza di una password secondo criteri di sicurezza standard, fornendo un punteggio e suggerimenti concreti per migliorarla.
Cosa fa?
Lo script controlla una password su 5 criteri:
	•	Lunghezza: almeno 8 caratteri, idealmente 12+
	•	Maiuscole e minuscole: presenza di entrambe
	•	Numeri: almeno una cifra
	•	Caratteri speciali: almeno un simbolo (es. ! @ # $ %)
	•	Password comuni: verifica che non sia tra le password più diffuse e violate (es. “123456”, “password”)
In base ai criteri superati, assegna un punteggio da 0 a 5 e un livello di sicurezza complessivo (Debole / Buona / Eccellente).
Perché l’ho fatto?
Sto approfondendo i concetti base di cybersecurity attraverso lo studio personale e in vista del mio percorso universitario in Informatica. Le password deboli restano una delle cause più comuni di violazioni informatiche: questo script mi ha permesso di applicare in pratica concetti teorici (criteri di robustezza, attacchi a dizionario) attraverso un piccolo strumento funzionante.
Tecnologie usate:
	•	Python 3
	•	re (espressioni regolari) – per l’analisi dei caratteri nella password
Come funziona
	1.	Lo script riceve una password (in questa versione, da una lista di esempio nel codice)
	2.	Esegue i 5 controlli di sicurezza
	3.	Calcola un punteggio complessivo
	4.	Stampa un report leggibile con suggerimenti specifici per ogni criterio non soddisfatto
  Esempio di output:
  Punteggio di sicurezza: 1/5
⚠️ Aggiungi sia lettere maiuscole che minuscole.
⚠️ Aggiungi almeno un numero.
⚠️ Questa è una delle password più usate al mondo: evitala assolutamente.
Livello complessivo: Debole: rischio di violazione elevato
Possibili sviluppi futuri:
	•	Aggiungere un input interattivo da tastiera invece della lista di esempio
	•	Integrare un controllo contro un database più ampio di password violate (es. tramite API “Have I Been Pwned”)
	•	Creare una semplice interfaccia grafica
