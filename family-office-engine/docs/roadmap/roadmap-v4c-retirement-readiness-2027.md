# V4C — Retirement readiness and current rules for 2027

## Mandato

Aggiornare la base normativa necessaria a valutare, con il motore deterministico, una possibile uscita dal lavoro. Il percorso deve distinguere regole pensionistiche, imposte e flussi netti, mantenere provenienza e periodi di validità e mostrare i dati mancanti. Non produce decisioni INPS né consulenza fiscale.

La roadmap V4B è chiusa. Questa è una nuova estensione autorizzata dall'utente il 2027-01-01. I suoi incrementi sono indipendenti dalla chiusura storica di V4.14 e non riaprono alcun suo finding.

### V4.21a - Ricognizione fonti ufficiali e perimetro di simulazione

**Stato:** `done`
**Tipo:** `docs`
**Dipende da:** V4.14, V4.15e (`done` nei rispettivi perimetri).
**Obiettivo:** registrare le fonti ufficiali pubblicate per il 2027 e confrontarle con i rule pack e il comportamento attuale della simulazione.
**Esito:** il rule pack teorico INPS disponibile è valido fino al 2026-12-31. Il decreto direttoriale del 16 ottobre 2026 pubblica nuovi coefficienti con decorrenza 2027-01-01. La legge 30 dicembre 2026, n. 242, art. 1, comma 29, introduce per il solo 2027 gli scaglioni IRPEF nazionali 23% fino a 28.000 euro, 33% da 28.000 a 55.000 euro e 43% oltre 55.000 euro. Il rule pack italiano di eligibility già riporta i requisiti 2027-2028, mantenendo un gap esplicito sull'importo dell'assegno sociale per quei due anni. Tale eligibility rule non viene modificata in V4.21b. Ogni applicazione individuale richiede fonti riconciliate, profilo supportato e documenti della persona.
**Perimetro osservato nel codice:** `work-exit-feasibility/v1` compone flussi pensionistici lordi e fabbisogno annuo; dichiara esplicitamente di non calcolare imposte o pensioni nette. Una data sostenibile attualmente prodotta non equivale quindi a una simulazione familiare completa al netto delle imposte.
**Fonti ufficiali consultate il 2027-01-01:**
- Ministero del Lavoro, decreto direttoriale 16 ottobre 2026 e tabella coefficienti con decorrenza 1 gennaio 2027: https://www.lavoro.gov.it/documenti-e-norme/normativa/decreto-direttoriale-16102026-coefficienti-trasformazione-montante
- Gazzetta Ufficiale, comunicato sul decreto coefficienti, GU n. 252 del 29 ottobre 2026: https://www.gazzettaufficiale.it/atto/vediMenuHTML?atto.codiceRedazionale=26A05619&atto.dataPubblicazioneGazzetta=2026-10-29&tipoSerie=serie_generale&tipoVigenza=originario
- Legge 30 dicembre 2026, n. 242, art. 1, comma 29, GU n. 302 del 30 dicembre 2026: https://www.gazzettaufficiale.it/eli/id/2026/12/30/26G00262/sg
- INPS, requisiti pensionistici aggiornati per 2027-2028, circolare n. 28 del 16 marzo 2026: https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.03.pensioni-requisiti-aggiornati-per-il-2027-e-il-2028.html
**Fuori scope:** modifica o attivazione di regole, calcoli personali, importazione di dati del nucleo e conclusioni su requisiti individuali.
**Verifica:** ricognizione ufficiale completata; nessun test runtime richiesto per questo incremento documentale.

### V4.21b - Regole versionate 2027 e gate normativo

**Stato:** `done`
**Tipo:** `functional`
**Dipende da:** V4.21a.
**Obiettivo:** predisporre candidati Knowledge e Rules per i coefficienti pensionistici e l'IRPEF nazionale 2027, riconciliare il regime transitorio dei requisiti pensionistici con tutte le fonti ufficiali applicabili e mantenere separati i pack storici.
**Gate:** fonte primaria, Knowledge, Rules versionate, fixture e test sintetici, quindi review normativa indipendente sul bundle esatto con periodo, ambito e hash. Nessun candidato è attivo prima del verdetto richiesto.
**Fuori scope:** applicazione a persone reali, imposte nette complete, addizionali locali, detrazioni o riconoscimenti amministrativi.
**Done quando:** la review normativa indipendente dà un verdetto sul bundle esatto; i test sintetici passano e i pack 2026 restano riproducibili.

La review indipendente finale ha dato **GO** sul manifest esatto SHA-256 `9f953b08fb050af18530f1f2a0e9a77af46f2ab307a068b549df5dca8cbf8055`; manifest e 16/16 artefatti con hash iniziali/finali coincidenti. Test mirati 27/27; suite Windows 1.109 passed, 583 subtest, 0 failure/error/skip. Roadmap audit, execution guardrails e diff-check passano. I pack 2027 restano candidati e inattivi; v6 eligibility non approvato. GO limitato allo scope manifest, non abilita V4.21c né la simulazione familiare.

### V4.21c - Simulazione di uscita con flussi fiscali dichiarati

**Stato:** `in_progress`
**Tipo:** `functional`
**Dipende da:** V4.21b.
**Obiettivo:** adeguare il percorso di simulazione affinché confronti grandezze omogenee. Redditi pensionistici lordi non devono essere sottratti direttamente da spese nette per dichiarare sostenibilità. La simulazione deve usare flussi netti documentati oppure calcolare soltanto il perimetro fiscale realmente supportato, dichiarando `partial` e i gap per imposte, addizionali e detrazioni mancanti.
**Fuori scope:** trasformare una proiezione in diritto pensionistico, certificare una decorrenza o fare raccomandazioni.
**Done quando:** i golden sintetici mostrano provenienza, anno fiscale, ipotesi e gap; casi che mescolano reddito lordo e spesa netta senza un trattamento fiscale esplicito non producono un esito `complete` o una data sostenibile non qualificata; casi privi di regole o dati producono esito parziale/bloccato; suite completa e gate indipendente passano secondo governance.

**Checkpoint implementativo 2027-01-01:** il work-exit mantiene il calcolo pensionistico lordo come scenario qualificato quando manca un flusso netto/fiscale completo: `status=partial`, `first_sustainable_exit_date=null`, candidata soltanto in `scenario_projection`, con pension basis, assunzione di spesa, anni fiscali candidati, tax `not_assessed` e `data_gaps`. Il comando `fo planning work-exit build` sul workspace corrente ha restituito `blocked_missing_inputs`; gli input dichiarati sconosciuti bloccano anche quando il placeholder è zero e i valori derivati restano null (valori personali restano nel workspace). Suite Windows 1.111 passed + 583 subtest, zero failure/error/skip. La review tecnica exact-hash sulla correzione ha dato PASS (manifest SHA-256 `aae595a5cd49ba01816979e2f0da91f4b7a2a1055629802e68c702600793bed5`, 3/3 hash stabili, 15 test mirati). Il reviewer conferma che il percorso con flussi netti documentati in work-exit resta da implementare: V4.21c nel suo insieme resta `in_progress`. [v4.21c-review-manifest.md](v4.21c-review-manifest.md).

**Conferma architetturale e ripresa CLI (2027-01-01):** l'architetto ha verificato il contratto `pension-income/v1` e `work-transition-readiness/v1`: il primo produce sempre `net.status=not_calculated` e work-exit legge il lordo; il secondo conserva provenance, membro, periodo e basis ma non fornisce un importo netto utilizzabile. Raccomanda un oggetto netto additivo, caricato/validato, con household/member e stream ID, importo annuale esplicitamente netto in EUR, anno e limiti esatti di copertura, riferimento alla fonte e SHA-256. Il calcolo netto deve richiedere copertura annuale completa, spesa su base netta esplicita, rispetto dei periodi iniziale/finale senza proroghe o prorata impliciti, matching del membro e deduplicazione fra netto documentato e benchmark lordo della stessa prestazione. Mancanze, mismatch, duplicati o periodi incompleti mantengono `first_sustainable_exit_date=null` con gap; il ramo lordo resta diagnostico. Questa è una modifica tecnica di contratto/consumer, non una nuova interpretazione normativa. Durante la selezione CLI l'utente ha scelto `0` per il payroll aggregato: nessuna associazione al coniuge perché il file non consente attribuzione personale. La successiva esecuzione reale del comando ha restituito `blocked_missing_inputs`, una candidata e tre gap; nessun dato personale è riportato qui.

## Decisione di sequenza

Eseguire V4.21a, poi V4.21b e infine V4.21c. Un incremento successivo non parte se il precedente resta bloccato o senza il gate normativo richiesto.
