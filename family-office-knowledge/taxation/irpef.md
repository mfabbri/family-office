# IRPEF nazionale

## Perimetro IRPEF nazionale 2025-2026

Questa nota copre solo l'imposta lorda IRPEF nazionale per il 2025 e il 2026, calcolata su un imponibile gia' determinato. Non copre detrazioni, trattamento integrativo, addizionali regionali o comunali, crediti d'imposta, oneri deducibili/detraibili, acconti, sostituti d'imposta o compilazione della dichiarazione.

## Fonte normativa

- **2025 storico.** Fonte primaria: Legge 30 dicembre 2024, n. 207, art. 1 comma 2, pubblicata in Gazzetta Ufficiale n. 305 del 31 dicembre 2024. Per il periodo d'imposta 2025 gli scaglioni sono:
  - fino a 28.000 euro: 23%;
  - oltre 28.000 euro e fino a 50.000 euro: 35%;
  - oltre 50.000 euro: 43%.
- **2026.** Fonte primaria: Legge 30 dicembre 2025, n. 199, art. 1 comma 3, pubblicata in Gazzetta Ufficiale il 30 dicembre 2025. La disposizione sostituisce nell'art. 11, comma 1, lettera b), TUIR le parole "35 per cento" con "33 per cento". Verificata il 2026-10-11 presso la Gazzetta Ufficiale: https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticoloDefault/originario?atto.codiceRedazionale=25G00212&atto.dataPubblicazioneGazzetta=2025-12-30&atto.tipoProvvedimento=LEGGE
  - fino a 28.000 euro: 23%;
  - oltre 28.000 euro e fino a 50.000 euro: 33%;
  - oltre 50.000 euro: 43%.

## Regola implementabile

I rule pack devono:

- applicare gli scaglioni del rispettivo periodo d'imposta in modo progressivo e contiguo;
- esporre `rule_id`, periodo di validita' e fonte;
- mantenere il pack 2025 storico separato dal pack 2026 aggiornato;
- produrre solo imposta lorda nazionale;
- dichiarare esplicitamente che la base imponibile deve essere fornita a monte;
- non stimare detrazioni o addizionali in assenza di rule pack dedicati.

## Avvertenze operative

La normativa fiscale puo' cambiare anche durante l'anno. Ogni modifica deve aggiornare prima questa nota, poi il rule pack, poi i test e infine l'integrazione engine. I risultati sono calcoli deterministici da regole versionate, non consulenza fiscale.

## Periodo d'imposta 2027 — candidato da review

La Legge 30 dicembre 2026, n. 242, art. 1, comma 29, inserisce per il solo anno 2027 il comma 5-bis nell'art. 11 del D.Lgs. 19 giugno 2026, n. 117 (Testo unico delle imposte sui redditi). Per il calcolo dell'imposta lorda nazionale, gli scaglioni applicabili sono:

- fino a 28.000 euro: 23%;
- oltre 28.000 e fino a 55.000 euro: 33%;
- oltre 55.000 euro: 43%.

La norma è stata pubblicata nella Gazzetta Ufficiale n. 302 del 30 dicembre 2026 ed è in vigore dal 1° gennaio 2027. Questo periodo resta distinto dal 2026, il cui limite superiore del secondo scaglione è 50.000 euro. Il perimetro del rule pack resta la sola IRPEF nazionale lorda su imponibile già determinato. Non calcola detrazioni, addizionali locali, crediti o conguagli.

Fonte primaria: https://www.gazzettaufficiale.it/eli/id/2026/12/30/26G00262/sg — verificata il 2027-01-01. Rule pack candidato `it.irpef-national.2027.v1`, in attesa di review normativa indipendente prima dell'attivazione.
