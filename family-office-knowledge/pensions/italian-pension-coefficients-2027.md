# Coefficienti di trasformazione INPS con decorrenza 2027

## Stato e perimetro

Questa nota registra il decreto ufficiale e la tabella dei coefficienti applicabile dal 1° gennaio 2027 al calcolo contributivo. È destinata al rule pack pensionistico teorico. I coefficienti non determinano da soli il diritto, la decorrenza amministrativa o l'importo netto della pensione. Il rule pack candidato resta non attivo fino alla review normativa indipendente sul bundle esatto.

## Decreto attuativo vincolante e periodo

Decreto direttoriale del Ministero del Lavoro e delle Politiche Sociali, di concerto con il Ministero dell'Economia e delle Finanze, 16 ottobre 2026. La tabella allegata ridetermina divisori e coefficienti con decorrenza dal 1° gennaio 2027. Pubblicazione ufficiale del decreto: https://www.lavoro.gov.it/documenti-e-norme/normativa/decreto-direttoriale-16102026-coefficienti-trasformazione-montante. Comunicazione in Gazzetta Ufficiale n. 252 del 29 ottobre 2026: https://www.gazzettaufficiale.it/atto/vediMenuHTML?atto.codiceRedazionale=26A05619&atto.dataPubblicazioneGazzetta=2026-10-29&tipoSerie=serie_generale&tipoVigenza=originario.

| Età | Divisore | Coefficiente |
|---:|---:|---:|
| 57 | 24,080 | 4,153% |
| 58 | 23,507 | 4,254% |
| 59 | 22,929 | 4,361% |
| 60 | 22,345 | 4,475% |
| 61 | 21,756 | 4,596% |
| 62 | 21,163 | 4,725% |
| 63 | 20,565 | 4,863% |
| 64 | 19,963 | 5,009% |
| 65 | 19,357 | 5,166% |
| 66 | 18,747 | 5,334% |
| 67 | 18,136 | 5,514% |
| 68 | 17,523 | 5,707% |
| 69 | 16,908 | 5,914% |
| 70 | 16,290 | 6,139% |
| 71 | 15,669 | 6,382% |

## Ruolo delle fonti e riconciliazione eligibility

Il decreto direttoriale è un atto attuativo vincolante, distinto dalla legge primaria. Il Ministero pubblica il decreto e la tabella; la Gazzetta Ufficiale n. 252 del 29 ottobre 2026 riporta un comunicato sul decreto, non il testo dell’atto. La decorrenza fissata dall’atto è 1 gennaio 2027. La circolare INPS n. 28 è prassi amministrativa distinta dal decreto e si collega al record `it.inps.circular-28-2026` del catalogo.

La riconciliazione documentale usa come baseline `it.inps-old-age-eligibility.2026-2028.v2` (periodo 2026-2028; SHA-256 `2b824d7ca46b4faa38a83a7cd2d53769bcda6713251e17146a6244a1b0edee9`; stato `source_bound_reviewed_limited`) per i requisiti ordinari nel perimetro FPLD/AGO. Il gap assegno sociale 2027-2028 è dichiarato nel pack e blocca le conclusioni eligibility dipendenti dalla soglia. `inps-old-age-eligibility-v6.json` è soltanto un candidato diagnostico, inattivo e non approvato; non è baseline e non viene attivato. L’importo dell’assegno sociale per il confronto soglia post-1995 resta un gap esplicito: non si deriva dai coefficienti e non si estende il dato 2026. La tabella coefficienti copre età intere 57-71; non autorizza estrapolazioni fuori intervallo o interpolazioni per età frazionarie. Il pack modella il periodo 2027-2028 in base alla revisione biennale, soggetto a controllo di eventuali atti successivi; dal 2029 i valori sono ipotesi e non regole ufficiali.

## Limiti

La simulazione teorica resta limitata ai dati contributivi documentati e ai profili ammessi dal servizio. Le proiezioni future sono ipotesi e non sono una previsione di legge futura. Restano separati requisiti di accesso, montante, decorrenza, tassazione e determinazione amministrativa INPS.

Verificata il 2027-01-01. Rule pack candidato `it.inps-theoretical-pension.2027.v1`; periodo e applicabilità sono soggetti alla review normativa indipendente e al controllo di eventuali fonti successive.
