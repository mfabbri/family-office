## Stato corrente - V4.21c (2027-01-01)

V4.21b è `done` con GO indipendente sul manifest exact-hash `9f953b08fb050af18530f1f2a0e9a77af46f2ab307a068b549df5dca8cbf8055`; nessun pack 2027 è attivo. V4.21c è `in_progress`: il ramo lordo è solo diagnostico e non pubblica una data sostenibile non qualificata; spesa/asset mancanti o marcati unknown bloccano i calcoli e restano null. Il review tecnico bounded ha dato PASS sul fix dei gap globali, ma non chiude l'incremento. L'architetto conferma che oggi non esiste un percorso utilizzabile per flussi pensionistici netti documentati. Il prossimo lavoro tecnico delimitato è introdurre un flusso netto opzionale con nucleo/membro e ID prestazione, importo annuale EUR esplicitamente netto, anno e periodo esatto, riferimento fonte e SHA-256 verificabile; confrontarlo solo con spesa dichiarata su base netta, copertura annuale completa e senza proroga o carry-forward. Flussi lordi, periodi parziali, fonti non verificabili, membri discordanti e duplicati devono restare gap e non produrre una data. Il lordo della stessa prestazione resta diagnostico e non si somma al netto.

La selezione CLI delle fonti ha lasciato intenzionalmente non associato il payroll aggregato al coniuge: l'utente ha scelto di mantenere aperto il gap perché il file non identifica i record per persona. Ultimo `fo planning work-exit build`: `blocked_missing_inputs`, una candidata, tre gap; nessun importo derivato o data sostenibile. Il dettaglio personale resta nel workspace.

## ID e titolo
V4.21c - Simulazione di uscita con flussi fiscali dichiarati

## Stato
`in_progress`

# Current Next Increment

> Checkpoint commit 2026-11-28: review tecnica v0.5 PASS sui due finding transitori; V4.14 resta `blocked` per il percorso numerico UE di produzione. Il tentativo di authoring UE e interrotto senza nuovi artefatti o approvazione. Ripresa delimitata: `roadmap/v4.14-eu-production-path.md`.

> Recupero autorizzato 2026-11-22: V4B attiva per V4.14, ancora `blocked` al gate integrato; V5 `done`, V6 `deferred`. Le chiusure V4.15-V4.20 restano valide per scenario_projection. Contratti, versioni runtime e finding residui: `roadmap/v4.14-recovery-plan.md`.
> Le due pre-review Sol/xhigh sul binding v11/v0.3 restano `PENDING` storiche, non GO e non NO-GO; non sono state riaperte.
> w-z-c ha superato review tecnica indipendente sul diff corretto. w-z-d ha rilevato blocchi di autorità, freshness, versioni Knowledge e compatibilità consumer. Il PASS tecnico non chiude V4.14.
> Le note storiche riportate sotto non definiscono il prossimo incremento: fanno fede le sezioni canoniche `## ID e titolo` e `## Stato` e il planner.

## Session closure - 2026-11-14

V4.14b-h ? chiuso come audit con exact-hash NO-GO; b-i ? done con GO Knowledge-only. b-j ? done con LIMITED GO Sol/xhigh exact-hash (attempt 2/3); focused 33/58 e suite Engine 917, zero failure/errori/skipped. Il terzo incremento autorizzato b-k ? il prossimo: integrazione CLI question-first del controllo evidenze art.3.1, senza valutare diritto o importi. V4.14 resta blocked fino al suo gate integrato IT/ES/UE.

## Stato aggiornato - 2026-11-08

V4.14w-p/q/r/s/t/u sono chiusi nei rispettivi perimetri limitati. w-t prova currentness Part II e assenza IT/ES per territorio UE solo fino al 2026-11-01 incluso; dal 2026-11-02 resta `not_assessed + data_gaps`. Nessun mapping nazionale o parent closure e approvato.

## Incremento completato - V4.14b-a - Primo mese di eligibility italiano pre-1996, path-specific

**Stato:** `done` nel solo perimetro path-specific approvato; V4.14 complessiva resta `blocked`.

**Domanda utente:** qual ? il primo mese in cui il percorso ordinario italiano pre-1996 risulta supportato dalle evidenze disponibili?

**Piano:** gate indipendente Sol/xhigh sulla ricerca mensile source-bound per il solo FPLD/AGO, coorte pre-1996, soglia ordinaria di 20 anni e pack 2026?2028. Riutilizzare la valutazione a data candidata gi? approvata; non introdurre conversioni o soglie nuove. Se GO, implementare servizio e test sintetici, poi review indipendente del diff.

**Output previsto:** primo mese del solo percorso, oppure `null` con `data_gaps`; revisione umana obbligatoria, provenienza e limiti espliciti. Non ? una prima data pensionistica complessiva.

**Fuori scope:** Spagna, coordinamento/pro-rata UE, altre gestioni, importi, riconoscimento, decorrenza economica, primo pagamento, dati personali e CLI utente.

**Esito pre-implementazione (2026-11-08): LIMITED GO Sol/xhigh.** Autorizzato solo il primo mese osservato il cui ultimo giorno soddisfa lo screening; month-end e un checkpoint tecnico, non una data giuridica. Pack immutato `it.inps-old-age-eligibility.2026-2028.v2`; FPLD dipendenti, ordinario, singola gestione, pre-1996. Review statica, hash 4/4 iniziali/finali, nessun test.

**Correzione provenance:** l?output lega ogni mese usato fino al primo mese qualificante ai relativi source_refs; esclude i mesi successivi dal supporto del risultato e include i riferimenti osservati nell?esito senza mese. La mancanza di riferimenti resta fail-closed.

**Verifica implementazione:** test mirati 32/0/0/0; suite Engine completa 884/0/0/0. Review finale Sol/xhigh: LIMITED GO, hash 4/4 uguali inizio/fine. Roadmap audit, planner schema, guardrail e diff-check passano. Storia lacunosa, mese parziale, provenienza/unita ambigue, periodo non coperto, pack non fresco, data di nascita ambigua, deroga o profilo fuori scope producono solo `null + data_gaps`. Anche dopo un GO V4.14 resta `blocked` fino alla chiusura degli altri stream e gate.

## Incremento completato - V4.14b-b - Gate source/exact-contract per primo hecho causante spagnolo

**Stato:** `done` come audit con **NO-GO**; nessun Rules/Tests/Engine/runtime autorizzato. 7/7 hash stabili.

La review ha individuato Knowledge come primo blocker: mancano percorsi RD 453/2022, prove actual/hypothetical, stato assicurativo e anchor, dettaglio giornaliero e copertura UE; Rules e servizio attuali non rappresentano il contratto v5/v8. Restano distinti soddisfacimento dei requisiti, hecho causante selezionabile, riconoscimento, decorrenza economica e pagamento. Currentness Annex VIII non verificata dal 2026-11-02. Fonti ufficiali: LGSS consolidata BOE, RD 453/2022, Seguridad Social e regolamenti UE 883/2004/987/2009. Nessun artefatto sottoposto a review ? stato modificato.

## Nota di sequenza - riapertura V4.14b-c

Il controllo completo della roadmap ha rilevato b-c `blocked`, predecessore piu antico ancora incompleto; b-d/e/f sono anch'essi bloccati e non eleggibili a valle. Il GO limitato b-g non chiude ne sblocca b-c. Riaperto b-c `in_progress` per review exact-hash della nota Knowledge aggiornata contro l'intero scope originario; nessuna semantica di Rules/Tests/Engine approvata.

## Incremento completato - V4.14b-c - Spanish ordinary retirement source-bound Knowledge matrix

**Stato:** `done` - GO Knowledge-only exact-hash b-c revalidation; hash `F9DB40C8024EB2966FE41EE691939B2107022B0405D8B05097EFB556A06D62B9`.

## Incremento completato - V4.14b-d - Corrective source-bound Knowledge for Spanish first-hecho-causante contract

**Stato:** `done` - GO Knowledge-only Sol/xhigh exact-hash sul proprio scope; SHA-256 `F9DB40C8024EB2966FE41EE691939B2107022B0405D8B05097EFB556A06D62B9`.

**Domanda:** quali regole di fonte, date e percorso devono essere esplicitate in Knowledge per quale ragione il contratto spagnolo v5/v8 non confonda anno/mesi, hecho causante, transizioni e coordinamento UE?

**Piano:** correggere esclusivamente la nota Knowledge secondo i finding puntuali b-c: perimetro RG ordinario, LGSS 205.1(b) anchor, tutti i rami RD 453/2022 e relativa transizione; distinguere i conteggi della guida amministrativa per 5.475 giorni e per la soglia anagrafica; tracciare il confine 01-05-2010 e il gate schema-specific Annex VIII Part II. Review indipendente Sol/xhigh sul file esatto.

**Fuori scope:** Rules, Tests, Engine, workspace/dati personali, calcoli/date individuali, importi/pro-rata e matching/runtime UE.

**Esito review:** NO-GO. Restano: perimetro RG non inequivocabile; date specifiche mancanti per art. 3.2(a); art. 4/tardiva domanda e LGSS 47.1 incompleti; riepilogo 2/15 contraddice l'anchor cessazione obbligo; guardrail v5 per cutoff, copertura continua, scenario versionato e stati no-candidate assenti. Il ciclo autorizzato ? esaurito; non sono state modificate Rules/Tests/Engine e nessun runtime ? autorizzato. V4.14 resta `blocked`.
## Esito storico - V4.14b-d - Corrective source-bound Knowledge for Spanish first-hecho-causante contract

**Stato:** `done` - GO Knowledge-only Sol/xhigh exact-hash sul proprio scope; SHA-256 `F9DB40C8024EB2966FE41EE691939B2107022B0405D8B05097EFB556A06D62B9`.

## Incremento completato - V4.14b-e - Spanish Knowledge contract reconciliation after b-d NO-GO

**Stato:** `done` - LIMITED GO Sol/xhigh exact-hash sul proprio scope; il NO-GO storico resta registrato e non viene trasferito.

**Domanda:** la nota Knowledge mantiene un confine RG ordinario inequivoco e rappresenta senza contraddizioni le date legali, gli anchor contributivi e i limiti probatori del contratto v5?

**Piano:** singolo file Knowledge: delimitare regime e percorsi fuori scope; completare art.3.2(a), art.4 e LGSS 47.1; unificare il doppio anchor 2/15 in tutto il documento; aggiungere cutoff as_of, copertura continua per famiglia, scenario futuro versionato e stati no-candidate distinti. Review normativa indipendente exact-hash.

**Fuori scope:** Rules, Tests, Engine, casi/dati personali, importi/pro-rata, calcoli e runtime UE.

**Esito review (2026-11-09):** hash start/end verificati per la nota Knowledge e i due artefatti Annex VIII: `F9DB40C8024EB2966FE41EE691939B2107022B0405D8B05097EFB556A06D62B9`, `428579412B0F6D00755E38A82372316EB6B5F67BA94CFC662FA126058E230381`, `F6AC74CF8DD4976405D91BA91D9537727903A24F67699C925CE03DBBCEFEA197`. GO sui guardrail v5, gerarchia delle fonti e LGSS 205.1(b); LIMITED GO sul solo ledger Annex VIII, valido per `[2019-08-01, 2026-11-02)` con gap dal 2026-11-02. Nessuna modifica o approvazione di Rules, Tests, Engine o runtime; la review non chiude V4.14 e non sblocca b-f/g.

**Gate:** due eventi sostanziali al massimo per questo incremento (editor + reviewer). NO-GO/PENDING mantiene bloccata la catena; nessun passo a valle senza un gate GO esplicito.

## Incremento completato - V4.14b-e - Spanish Knowledge contract reconciliation after b-d NO-GO

`done`

## Incremento completato - V4.14b-f - Spanish Knowledge temporal and source-provenance reconciliation

**Stato:** `done` - GO Sol/xhigh exact-hash sul candidato corretto `5CA74B4CBE4DA7EBB74F5CBED3673FA3429BD9A4FE93F513AD7544D35D504833`.

**Esito:** la prima review ha trovato che la validità del pack era prescritta solo per le date candidate. La correzione richiede copertura per ogni data dell'intero intervallo dichiarato completo e `unknown + data_gaps` per ogni lacuna. Review finale GO exact-hash, hash iniziale/finale coincidente `5CA74B4CBE4DA7EBB74F5CBED3673FA3429BD9A4FE93F513AD7544D35D504833`; gli altri finding b-f sono stati confermati.

**Fuori scope:** Rules, Tests, Engine, file catalogo/ledger, matching/risultati UE, dati personali e runtime.

**Gate:** chiuso con GO limitato alla nota Knowledge/evidence; nessuna ricertificazione Rules, Tests, Engine o runtime.

**Sequenza autorizzata:** l'utente ha autorizzato tre incrementi consecutivi in ordine di roadmap. Questo è il primo; il controllo di sequenza va ripetuto prima di selezionare b-g.

**Cronologia review (2026-11-09):** NO-GO sul candidato `F9DB40C8024EB2966FE41EE691939B2107022B0405D8B05097EFB556A06D62B9` per copertura incompleta del range; correzione bounded applicata; review finale GO sull'hash `5CA74B4CBE4DA7EBB74F5CBED3673FA3429BD9A4FE93F513AD7544D35D504833`.

## Incremento bloccato - V4.14b-f - Spanish Knowledge temporal and source-provenance reconciliation

**Stato:** `blocked` dopo review Sol/xhigh exact-hash NO-GO; SHA-256 esatto `A6C6F07513ADFB08DF16246CADECB97598AAAECBC7C1A922CBDC8A7CD1AEAE3`.

Il review b-f ha mantenuto PASS su temporalità, ledger/Annex VIII e precedenti rilievi legali; resta un solo finding sulla gerarchia dell'autorità delle fonti: i link BOE consolidati erano sotto fonti normative ufficiali senza ruolo esplicito e mancavano i record di pubblicazione primaria diretta. Nessuna modifica a Rules, Tests, Engine o runtime.

## Incremento esaminato - V4.14b-h - Spanish first eligibility month pre-implementation revalidation

**Stato:** `blocked` - NO-GO; no implementation.
**Piano:** one final exact-hash review of whether current Knowledge, Spanish rules, consumer and tests support a narrow first eligibility date/month for ordinary Regimen General only. Check the b-b findings: RD 453/2022 paths, LGSS 205.1(b) predicates, daily versus monthly granularity, actual/hypothetical periods, insurance/contribution/cessation facts, rule-pack validity and EU limits. No code or rule changes in this audit.
**Fuori scope:** individual outcomes, amounts/pro-rata, recognition, economic effect, payment, other regimes, full IT/ES/EU timeline.
**Gate:** fresh Sol/xhigh exact-hash review on 2026-11-14 returned NO-GO with 7/7 start/end hashes equal. The minimum blocker is an executable, versioned single-path RG contract with daily granularity, correct LGSS/RD 453/2022 anchor, insurance/contribution/cessation facts, currentness enforcement and UE-unknown gaps. No implementation is authorized; V4.14 and V4.15 remain `blocked`.

## Incremento completato - V4.14b-i - Spanish statutory-source currentness reconciliation

**Stato:** `done` - GO exact-hash Knowledge-only, attempt 3/3.
**Piano:** reconcile LGSS/RDL 31/2026 primary sources, affected provisions and legal effective dates for ordinary RG eligibility and contribution-obligation anchors; Knowledge-only update; exact-hash Sol/xhigh gate.
**Verifica:** Sol/xhigh confirms candidate SHA256 `33CCE3C2036B596611701E4BAF582FA6AB27F0D60045B9A98528E2A2CE501B55` unchanged; 18 focused tests and full Engine 884 + 372 subtests, zero failures/errors/skips. GO limited to Knowledge/currentness; no Rules/runtime recertification.

## Incremento completato - V4.14b-j - Spanish ordinary RG daily eligibility contract

**Stato:** `done` - LIMITED GO exact-hash Sol/xhigh, attempt 2/3; validator-only scope.
**Scope:** una sola via ordinaria RG; input giornalieri source-bound, status e obbligo contributivo; anchor LGSS 205.1(b); distinzione RD 453/2022; validità pack e gaps fail-closed. Contract e regressioni sintetiche su transizioni 2026/2027, prima di qualsiasi runtime.
**Strategia parent validata da fo_architect:** b-j ha ora LIMITED GO exact-hash; b-k ? formalmente attivo come integrazione CLI evidence-only. Solo dopo b-k si torna ai blocker source/contract IT/ES/UE e all?integrazione timeline Engine; la timeline pensionistica resta non implementata. V4.14 si chiude solo con GO indipendente sul pacchetto integrato e suite/governance verdi. Il piano completo e gli stop gate sono nella roadmap V4.14.

## Incremento completato - V4.14b-k - Spanish ordinary RG evidence validator CLI integration

## Incremento corrente - V4.14w-x - Annex VIII Part II exact-currentness reconciliation after 2026-11-01

**Stato:** `in_progress` - audit normativo read-only, nessuna modifica agli artefatti Knowledge/Rules/Engine.
**Obiettivo:** determinare se la currentness di Annex VIII Part II e l'assenza IT/ES possano essere supportate oltre 2026-11-01 da una catena completa di atti UE ufficiali.
**Evidenza preliminare:** il contratto corrente e Rules v10 hanno limite half-open 2026-11-02; PE-CONS 29/26 va verificato per pubblicazione/efficacia e modifiche di Part II. L'assenza in Part II non autorizza mapping nazionali.
**Gate:** review indipendente Sol/xhigh exact-hash sulla source chain; se manca una fonte OJ completa, mantenere `not_assessed + data_gaps` e fermare lo slice. Nessuna modifica prima del verdetto. V4.14 resta blocked.


**Stato:** `done` - LIMITED GO Sol/xhigh exact-hash al tentativo finale 3/3; solo CLI evidence-only.
**Obiettivo:** esporre il contratto evidence-only approvato tramite CLI question-first, con output leggibile, facts/data_gaps/limiti/prossima azione; eventuale salvataggio solo nel workspace.
**Fuori scope:** esiti legali o finanziari individuali, calcolo, timeline IT/ES/UE e chiusura V4.14.
**Gate:** CLI report-only; nessuna scrittura; output pensionistici `not_assessed`; focused 41 test + 81 subtest; suite Engine 925/0/0/0; Sol/xhigh LIMITED GO exact-hash finale su hash `main.py=21243EF05F72FC09B5C7F15DA3E7AB639573180C3DA495F6FFEEF8668043370D` e test `3CDB5D07234DD4DC9B4ED59EEF98079F3AFAC4F0DF4D8B85929039C049303E6C`; audit, schema, guardrail e diff-check passano. V4.14 resta blocked dal gate integrato IT/ES/UE.

## Ultimo incremento completato - V4.14b-g - Spanish Knowledge source-authority hierarchy revalidation

**Stato:** `done` - limited GO on source-authority, exact hash.
**Esito:** corrected the RD 453/2022 consolidated locator from `/453` (original publication) to `/453/con` (informational consolidated text). Sol/xhigh verified the exact candidate hash `C4EEAB52F00D4535153E924BD4DB6C3606B6D3169918F3C7579FD14D1497ED92` unchanged at review start/end; the direct BOE publication records and Seguridad Social guidance labels also passed. Full Engine suite in repository venv: 884 tests, 0 failures, 0 errors, 0 skipped. Roadmap audit, guardrails, model-routing validation and diff-check passed.
**Limiti:** no Rules/Tests/Engine/runtime recertification. V4.14 remains `blocked` by its full-contract gate; no downstream increment is eligible.

## Ultimo incremento completato - V4.14z-b-a - Art. 57 minimum evidence contract parent reconciliation

**Stato:** `done` - GO LIMITED, solo specifica documentale/minimum-evidence v0.2.2; incremento 3/3.

**Piano:** review normativa exact-hash della candidata documentale Art.57 v0.2.2 e versioni/evidenze successive. Riconciliare i NO-GO v0.2/v0.2.1: `supported_complete` non prova il perimetro completo; serve fonte source-bound `institution_scope_established`; l'ultimo Stato richiede prova dell'evento/condizioni, non ordinamento; distinguere istituzione competente e payer; c14n-v4/Annex VIII sono guardrail tecnici; gap non provati restano fail-closed.

**Fuori scope:** runtime/Rules/calcoli/fixture individuali, workspace, mappature nazionali, payer o pagamento, currentness Annex VIII oltre 2026-11-01.

**Gate:** review indipendente Sol/xhigh exact-hash. Timeout/PENDING o finding irrisolti mantengono V4.14z-b blocked. GO documentale non sblocca V4.14w o V4.14 complessiva.

**Esiti precedenti 2026-11-08:** V4.14w-w GO + suite Engine 878/0/0/0; V4.14x-a GO LIMITED 4/4 finding, hash 9/9; schemi v0.4/v0.2 validi. Currentness oltre 2026-11-01 resta gap.

**Esito V4.14z-b-a:** GO LIMITED su sei finding, 8/8 hash inizio/fine; `supported_complete` non basta, perimetro richiede fonte, oggetto coordinato comune non identico ai benefit nazionali, Last-State legato all?evento e mai all?ordine, date distinte, c14n/Annex come guardrail, gap fail-closed. Non chiude V4.14 e non approva runtime. L?ultimo locator OJ puntuale per Reg.988/2009 art.1(16) non ? stato verificato.

**Blocco residuo:** V4.14 complessiva resta `blocked` per predecessori funzionali/territoriali non completati. ? stato autorizzato un nuovo ciclo; V4.14b-a ? il slice selezionato e V4.14 resta bloccata.

## Incremento completato — V4.14w-v — Event-specific pension evidence and amount-basis contract

**Stato:** `done` nel solo perimetro Knowledge/schema/test evidence-only; LIMITED GO exact-hash ricevuto. V4.14/V4.15 restano bloccate.

**Gate exact-version intermedio 2026-11-08:** Sol/xhigh NO-GO sul primo candidato (6/6 hash corrispondenti). Finding: source identity/version/validità/transitional scope non collegate con l'evento e l'`as_of_date`; authority non vincolata per `not_applicable` e retroattività; `gross_documented` senza fonte e gap `unknown`/`mixed` non specifici; test avversari insufficienti. Un corrective pass è stato eseguito come evento 3/4.

Il precedente working ID `V4.14aa` collideva con l'alias storico di V4.14w-a; il micro-incremento è rinumerato V4.14w-v. V4.15 resta ineleggibile finché V4.14 è bloccata. L'utente ha autorizzato tre incrementi consecutivi, ma ciascuno resta subordinato alla chiusura del predecessore e ai propri gate.

**Obiettivo:** introdurre un contratto candidato v2 che leghi ogni evento a ruoli probatori e metadati specifici, chiarisca decisione/notifica, decorrenza/retroattività e ordine/accredito, separi la base importo pensionistico dagli eventi e renda deterministici gap e `not_applicable`. Nessun dato personale, importo o data individuale.

**Piano:** Knowledge v2 + nuovo schema v2 e regressioni schema sintetiche, preservando v1. Nessuna modifica Rules/consumer/runtime in questo incremento. Implementazione v2 con prove per evento, metadati fonte/versione/applicabilità, gap stabili, stato transitorio, ramo retroattivo esplicito, decisione distinta dalla notifica, accredito distinto dall'ordine e base lordo/netto separata senza valori o formule. Dopo il diff, review indipendente Sol/xhigh sul set esatto; un GO limitato rende eleggibile la pianificazione dell'incremento 2, non chiude V4.14.

**Corrective pass integrato:** provenienza, digest, autorità, versione, applicabilità, copertura evento/as-of e ramo transitorio sono registrati in oggetti strutturati; stati di copertura non risolti richiedono gap bloccanti. Il contratto e i test rifiutano autorità errata per `not_applicable`/retroattività, fonte lorda assente, gap d'importo non corrispondenti e disallineamenti di date/evento. Il JSON Schema dichiara che la validazione strutturale non autentica fonti o asserzioni di copertura; non c'è consumer/runtime abilitato.

**Esito ciclo precedente Sol/xhigh exact-version (evento 4/4): NO-GO.** Tutti i 6 hash finali corrispondevano. Restavano: intervallo legale non verificato rispetto alla data evento/retroattività; contraddizione tra status di scope esterno e prove interne; `net_documented` senza giurisdizione/periodo; regressioni insufficienti per questi casi.

**Nuovo ciclo autorizzato 2026-11-08:** l'utente ha autorizzato un ulteriore ciclo correttivo e ha chiesto di procedere con gli altri incrementi. Si riprende prima V4.14w-v (predecessore più antico), con budget massimo 4 eventi: correzione, review exact-hash, una correzione residua se necessaria, review finale. Nessun incremento 2/3 prima di un LIMITED GO e nuova verifica roadmap; nessun calcolo individuale o runtime.

**Verifica ciclo precedente:** 15 test mirati e suite Engine completa 869/0/0/0; schema Draft 2020-12 valido; schema v1 immutato. I test verdi non hanno superato il NO-GO normativo. Nuovi test su intervalli, status transitorio e netto documentato sono richiesti nel ciclo corrente.

**Review intermedia ciclo 2:** Sol/xhigh NO-GO exact-hash, 6/6 corrispondenti. Finding: `unknown` con prova interna `applicable`; gap transitorio ammesso come `warning` quando lo scope è risolto; `source_version` composto solo da spazi; mancava test positivo per upper bound aperto.

**Corrective pass finale:** lo schema lega lo status esterno alle prove interne, rifiuta `transitional_branch_unknown` a ogni severità per scope risolti e impone versioni con almeno un carattere non whitespace. I test dimostrano accettazione dopo `valid_from` per eventi supportati e prove retroattive con `valid_to=null`.

**Esito review finale ciclo 2 (evento 4/4): NO-GO.** Tutti i sei hash forniti corrispondono all'inizio e alla fine della review. Le correzioni normative del ciclo sono confermate, ma il test module ha rimosso le tre regressioni storiche del contratto v1 e nessun test Engine restante riferisce lo schema v1. Finding bloccante: mantenere i tre test v1 insieme ai 21 test v2. Test v2 21/0/0/0 e suite Engine 875/0/0/0; il risultato positivo dei test non supera il finding di copertura. Budget 4/4 esaurito; incremento 2/3 non selezionati. Serve nuova autorizzazione per una correzione e review.

**Correzione bounded 2026-11-08:** le tre regressioni storiche v1 sono state ripristinate nello stesso modulo accanto alla suite v2; schema v1, Rules e runtime non sono stati modificati. Focused v1+v2 24/0/0/0; suite Engine completa 878/0/0/0 fuori sandbox; schema Draft 2020-12 e diff-check validi. Review Sol/xhigh exact-hash delegata: LIMITED GO ricevuto, 6/6 hash corrispondenti all'inizio e alla fine. Il GO è limitato a Knowledge/schema/test evidence-only; nessun Rules/runtime/consumer/calcolo e nessun incremento 2/3 selezionato.

**Sequenza autorizzata:** 1/3 è V4.14w-v. Gli incrementi 2 e 3 saranno selezionati solo dopo verifica del gate e del predecessore; nessuna autorizzazione a saltare un NO-GO o ad abilitare calcoli individuali.

## Incremento completato 3/3 - V4.14w-u - Annex VIII Part II bounded currentness contract

**Stato:** `done` - LIMITED GO indipendente Sol/xhigh sul candidato exact-hash, 11/11 hash verificati due volte; finding del primo NO-GO risolti.
**Evidenza legale limitata:** solo UE, intervallo `[2019-08-01, 2026-11-02)`; 1 novembre 2026 incluso, dal 2 novembre `not_assessed + data_gaps`.
**Implementazione:** Knowledge v0.2/schema e Rules v10 evidence-only; il builder non emette risultati pensionistici, entitlement, obblighi di pagamento o importi. Baseline v0.1/v0.4/v9/v8 invariati.
**Verifica:** modulo mirato 69/0/0/0; suite Engine 857/0/0/0; schema, roadmap audit, guardrails e diff-check verdi.
**Limite:** chiude solo w-u. V4.14w e V4.14 restano bloccati; sequenza utente 3/3 esaurita.

## Incremento completato 1/3 - V4.14w-s - Annex VIII applicability exact-version post-implementation review

**Stato:** `done`
**Esito:** GO limitato exact-version Sol/xhigh; 8/8 hash corrispondenti; nessun matching reale o output individuale approvato.
**Dipendenza piu antica:** V4.14w remains blocked on post-snapshot currentness and approved Annex applicability for concrete schemes.
**Obiettivo:** independent bounded review of exact Knowledge v0.1, Rules v9, service/test and immutable v0.4/v8 baselines.
**Scope:** source-binding of State/date, ledger completeness and selected version, EU territory, both match bases, currentness to snapshot, fail-closed after snapshot, half-open boundaries, no payer/entitlement/payment inference.
**Gate:** exact hashes, source citations, limited GO/NO-GO and residual gaps; suite Engine 853/0/0/0 and governance checks pass independently. No reviewer edits or follow-up retry in this increment.
**Esito finale:** ledger source-only, match positivo richiede mapping nazionale ufficiale separato; post-snapshot resta not_assessed. Il parent non ? chiuso. Prossimo blocco minimo da analizzare: currentness Part II dopo lo snapshot 2019.

## Incremento completato 2/3 - V4.14w-t - Annex VIII Part II post-snapshot currentness audit

**Stato:** `done`
**Esito:** limited GO Sol/xhigh for Part II through 2026-11-01 inclusive, EU-only; exact-currentness 2026-11-02 to 2026-11-07 remains unresolved.
**Obiettivo:** audit normativo indipendente della catena EUR-Lex Annex VIII Part II dopo lo snapshot v0.4, fino agli atti 2026.
**Scope:** date, atti, testo modificato, distinzione Part I/Part II, status IT/ES absence, territorial scope e precise currentness boundary.
**Gate:** audit completato sul perimetro temporale indicato; questo esito non abilita runtime o scheme match.

## Incremento chiuso - V4.14w-p - Immutable Annex VIII source-ledger catalogue

**Status:** `done` - limited GO exact-version; source-ledger only.
**Gate:** V4.14w-o GO limited to a separate `source_ledger_only` artifact; exact OJ text and half-open versions; Rules v8 stays `unavailable`; no matching.
**Corrective evidence:** v0.2/v0.3 remain byte-identical; v0.4 has 26 version rows/23 at snapshot, exact six-CELEX and EUR-Lex URL allowlists, required scope limits, fail-closed mutation/continuity tests, and snapshot-only status. SE-1 text and locator match OJ L 284 p.57 and OJ L 349 p.46.
**Authorized final scope:** preserve v0.2/v0.3; clone corrected candidate as immutable v0.4; set SE-1 2009 locator to p.57; assert exact locator for each relevant entry/version; then one Sol/xhigh exact review.
**Verifica:** implementazione Terra/medium e review normativa Sol/xhigh (massimo due eventi), test mirati, suite Engine completa 0/0/0, roadmap audit, schema planner, execution guardrails e `git diff --check`.
**Stop:** mismatch with the OJ, non-reproducible tests or a need to enable matching keeps w-p `blocked`/`in_progress`; the parent remains blocked.
**Final result:** one final correction and exact-version review completed; 12/12 hashes matched. Full Engine 848/0/0/0; w-p closed only for the source-ledger deliverable.

## Closed increment - V4.14w-n - Article 57(3) payer-free Rules v8 and fail-closed validator slice

**Status:** `done`
**Evidence:** exact Sol/xhigh review GO, 13/13 hashes matched; focused Engine 181/0/0/0; complete Engine 841/0/0/0; governance gates pass.
**Contract:** v7 remains byte-identical; v8 only removes payer attribution and is explicit default. Unsupported evidence remains `not_assessed + data_gaps`; Annex VIII unavailable.
**Limit:** w-n does not decide payer, competent institution, entitlement, recognition, effective date or payment, and does not close V4.14w/V4.14.

## Incremento chiuso — V4.14w-j — Art. 57 fail-closed, transition provenance, deterministic Decimal contract

**Stato:** done
**Evidenza:** v0.28/v7 exact-hash review normativa e tecnica GO; focused Engine 92/0/0/0; suite completa 836/0/0/0; governance verde.
**Perimetro:** correggere e verificare soltanto il source-bound Title-II/Art. 87a e i contratti di fail-closed/provenance già approvati. I baseline v0.25/v5 e i candidati storici v0.27/v6 restano immutati.
**Limiti:** nessun esito individuale, payer, riconoscimento, decorrenza, pagamento, classificazione Annex VIII production o chiusura dei parent V4.14w/V4.14.

## Incremento chiuso — V4.14w-d — Art. 57 v0.21 registry content and coverage binding

**Stato:** `done` — riconciliazione sulla base del runtime v0.22/c14n-v4, regressioni pubbliche v0.23 e review indipendente GO limitato già registrati; w-b, w-c e w-d sono chiusi.
**Evidenza:** i finding w-d su unicità ID/ref, digest contenuto, issuer/manifest e coverage temporale risultano coperti; V4.14w-h li dichiara risolti nel perimetro verificato. Suite corrente Engine 809/0/0/0. L'incremento successivo è la timeline V4.14, ancora bloccata dal NO-GO normativo e dai gap nazionali/UE; non è eleggibile per simulazione individuale.
**Limite:** nessuna modifica funzionale o nuova interpretazione; nessuna estensione del GO a V4.14w/V4.14, Annex VIII production o casi individuali.

## Incremento chiuso — V4.14w-c — Art. 57 v0.20 evidence registry reconciliation

**Stato:** `done` — riconciliazione dello stato sulla base del pacchetto v0.22/c14n-v4 + regressioni v0.23 già testato e approvato con GO limitato exact-version; nessuna modifica funzionale necessaria.
**Ordine:** w-b, w-c e w-d sono done in sequenza; nessun incremento a valle è stato selezionato.
**Evidenza:** 140 test mirati, suite Engine 781/0/0/0 e review Sol/xhigh GO al gate w-g; w-h dichiara w-c risolto nel perimetro revisionato. Suite Engine corrente dopo w-b: 809/0/0/0.
**Limite:** si riconcilia w-c soltanto; nessun trasferimento di GO a V4.14w/V4.14, nessuna inferenza individuale/payer, Annex VIII production o nuova interpretazione normativa.

## Incremento chiuso — V4.14w-h — Art. 57 exact-version status reconciliation

**Stato:** `done` — audit completato con NO-GO tecnico/provenance; il parent resta bloccato.
**Tipo:** `governance`
**Obiettivo:** ottenere una singola review indipendente Sol/xhigh dell'esatto pacchetto Art. 57 v0.22/c14n-v4 con regressioni v0.23, quindi riconciliare soltanto gli stati che il verdetto supporta e identificare il più antico blocker V4.14 ancora reale.
**Scope:** review read-only di Knowledge v0.22/v0.23, Rule Pack v0.22, consumer Engine e test pubblici; confronto con i NO-GO v0.18-v0.21 e gli stati V4.14w/x/y/z-b/z-c. Nessuna interpretazione individuale.
**Fuori scope:** modifiche ai file Knowledge/Rules/Engine già dirty; casi o dati personali; Annex VIII production; inferenza di eligibility/pagatore/riconoscimento/decorrenza/pagamento; chiusura di V4.14 complessiva.
**Gate:** una review bounded Sol/xhigh, senza retry. Se NO-GO, timeout o nuovo gap semantico, mantenere `blocked` e chiedere una nuova autorizzazione prima di ulteriori modifiche. Se GO limitato, registrare esattamente artefatti, versione, perimetro ed esclusioni.
**Verifica di chiusura:** suite Engine completa con 0 failure/errori/skipped, roadmap audit, schema planner, execution guardrails e `git diff --check`; non accedere a dati personali.

**Esito 2026-10-30 — NO-GO tecnico/provenance:** w-c/w-d risultano risolti nel perimetro v0.22; w-a/w-b mantengono un residuo perché i riferimenti Last-State non sono pienamente legati a registry/contenuto. Il reviewer rileva anche input Last-State malformati che possono sollevare eccezioni, assenza dell'asserzione identificativa v0.23 nel pacchetto test esaminato, traceability transitoria incompleta e rounding non isolato dal Decimal context. w-e/f/g restano GO limitati; non chiudono V4.14w/V4.14. V4.14x mantiene il residuo del catalogo Annex VIII machine-readable/temporale; z-b v0.1 è storicamente superata da z-c v0.2.2, che non approva il runtime. Il run mirato del reviewer ha avuto 6 pass e 2 errori temp-directory (non è un gate valido); la suite Engine completa locale è passata (803 test, 0 failure, 0 errori, 0 skipped). Nessun file Knowledge/Rules/Engine è stato modificato. Esito registrato e residui aperti nella roadmap.

## Incremento chiuso — V4.14w-a — Art. 57 evidence-binding runtime fail-closed slice

**Stato:** `done` — GO limitato exact-version v0.24/c14n-v4.
**Tipo:** `functional`
**Obiettivo:** chiudere i residui Last-State v0.18/v0.22 in sequenza: input tipizzato fail-closed e prove risolte nel registry per contenuto, issuer e coverage coerenti con manifest/caso/beneficio.
**Limiti:** nessuna inferenza di ultimo Stato legale, payer, entitlement o pagamento; Annex VIII resta fail-closed; solo fixture sintetiche.
**Piano:** review normativa Sol/xhigh del contratto tecnico; Knowledge → Rules → Tests → Engine; implementazione Terra; review Sol/xhigh exact-version sul diff; suite Engine completa e guardrail prima della chiusura.
**Esito e verifica (2026-10-30):** Last-State malformato e riferimenti registry non validi fail-closed; integrità, issuer, copertura e digest sono source-bound; non viene emesso uno Stato legalmente “ultimo” né inferito payer/competenza/pagamento. GO indipendente limitato al candidato esatto v0.24/c14n-v4. Suite Engine 805 test, 0 failure/errori/skipped; roadmap audit, schema planner, guardrail e diff-check verdi.
**Secondo incremento autorizzato:** nessun incremento a valle è chiuso da questo GO. Selezionare solo il predecessore più antico dopo audit roadmap e verifica dell'intera sequenza.

## Chiusura verificata V4.15b (2026-10-25)

V4.15b è `done` nel perimetro del corrective pass tecnico: digest vincolato allo snapshot byte e fail-closed su mutazione, conflitti cronologici globali anche con date intermedie mancanti, `benefit_type=other` non promosso. Test mirati 16/0/0, suite Engine 797/0/0/0, review tecnica indipendente exact-version GO. V4.14/V4.15 restano bloccate dai prerequisiti separati.

**Stato corrente dell'incremento:** `done`
**Stato:** `done`

## Incremento corrente — V4.15b — Source-bound RITA fund-stream intake and validation
**Stato:** `done`

## Incremento corrente — V4.15b — Source-bound RITA fund-stream intake and validation

**Stato:** `blocked` — re-review tecnica exact-version NO-GO residua; nuovo corrective pass richiede autorizzazione esplicita.
**Tipo:** `functional`
**Obiettivo:** intake CLI guidato, workspace-local e validazione deterministica del flusso RITA esplicitamente documentato/accettato dal fondo, secondo il contratto source-bound RITA stream v0.1 già revisionato.
**Contratto candidato:** `rita-fund-stream/v1`; conservare separati eligibility solo se attestata, richiesta, accettazione, schedule, pagamenti attestati, importo lordo/periodicità, stato fiscale, fondo/issuer, currency, coverage/as-of e source refs. Ogni campo non provato è `unknown`/`null` con `data_gaps`.
**Fuori scope:** cambiare eligibility o soglie di `rita-rule-pack/v1`; calcolare RITA, importi, netto, rendimento o diritto pensionistico; inferire accettazione/pagamento da richiesta o cessazione; comporre `retirement-bridge-timeline/v1`; accedere a dati personali fuori dal workspace; sbloccare V4.14/V4.15.
**Verifica:** test sintetici per campi/prove mancanti, conflitti tra date, schedule e pagamenti, importi/periodicità; percorso question-first senza JSON manuale ordinario; test mirati e suite Engine completa con 0 failure/errori/skipped; review tecnica indipendente Terra/high; planner schema, roadmap audit, execution guardrails e diff-check.
**Stop:** se per implementare occorre stabilire eligibility, decorrenza legale, diritto o semantica normativa non contenuta nel contratto v0.1, lasciare `blocked` e richiedere gate Sol/xhigh. Il completamento di V4.15b non rimuove i blocker V4.14 né abilita il composer V4.15.

**Checkpoint (2026-10-20):** 10 test mirati e suite Engine completa 791/0/0/0 passano sul primo candidato (suite eseguita con `.venv`, dove è presente `jsonschema`). La review tecnica indipendente ha dato NO-GO limitato con tre P1: digest non fissato al momento della trascrizione; fatti promossi senza `benefit_type=rita` attestato; conflitti cronologici sovrapposti non aggregati. P2: bozza con `as_of` invalida non riprendibile. Un solo corrective pass bounded e re-review sono in corso; i risultati precedenti non chiudono il candidato corretto.

**Post-fix checkpoint (2026-10-20):** corretti i quattro finding con binding SHA-256 alla trascrizione, gating stretto su `benefit_type=rita`, valutazione indipendente dei conflitti e ripresa della bozza con data invalida. Parent: test mirati 14/0/0/0 e suite Engine completa 795/0/0/0; roadmap audit, planner schema, execution guardrails e diff-check passano. Re-review tecnica exact-version del candidato corretto ancora pendente; incremento resta `in_progress`.

**Esito re-review (2026-10-20):** NO-GO exact-version, limitato al candidato tecnico V4.15b. Finding residui: P1 la ripresa di una trascrizione interrotta può acquisire l'hash dopo una mutazione della fonte e legare il vecchio valore ai nuovi byte; P1 le date non adiacenti restano promosse in timeline parziali senza gap (es. request dopo scheduled_end se acceptance/start mancano); P2 `benefit_type=other` resta valorizzato come fatto, nonostante l'esclusione del resto. Il test, la suite 795/0/0/0 e i gate di governance restano verdi ma non superano il NO-GO. V4.15b è `blocked`; un ulteriore correttivo/review richiede nuova autorizzazione esplicita.

## Incremento precedente — V4.15a — RITA V2 source and retirement-bridge readiness audit

**Stato:** `done` — GO documentale limitato alla RITA stream v0.1; nessun GO runtime o rimozione dei blocker V4.14/V4.15.

## Incremento precedente - V4.14w-d - Art. 57 v0.21 registry content and coverage binding

**Stato:** `blocked` — review normativa exact-version v0.21/c14n-v4 conclusa con NO-GO limitato. V4.14w-c/v0.20 resta a sua volta `blocked` e non approvata.
**Tipo:** `functional`
**Obiettivo:** chiudere esclusivamente i finding P1 del NO-GO v0.20: unicità di ID e riferimenti, digest SHA-256 verificato sul contenuto, issuer coerente col manifest e copertura temporale verificata.
**Scope:** Knowledge v0.21 → Rule Pack → test sintetici → Engine; controlli fail-closed, senza nuova semantica legale, inferenza payer o match Annex VIII. Contenuti reali restano in `family-office-workspace/`.
**Gate:** test mirati 138/0/0/0 e suite Engine completa 779/0/0/0; roadmap audit, execution guardrails, schema planner e diff-check passano. Reviewer Sol/xhigh: NO-GO P1. (1) Registry bypassato in rami non-relief/Annex prima dei controlli di integrità; (2) valutazione root Art.57(1) non riconciliata con quella per istituzione. Il reviewer ha confermato validatore isolato, c14n-v4, Annex VIII fail-closed e non-inferenza payer.
**Stop condition:** runtime v0.21 non approvato. Correzione richiede micro-incremento v0.22 con regressioni end-to-end e una nuova review exact-version; il budget di delega autorizzato per questo ciclo è esaurito.

## Incremento precedente - V4.14w-f - Art. 57 v0.23 public-boundary regressions

**Stato:** `done` — GO normativo limitato alla candidata v0.23/c14n-v4 per regressioni al public builder/output e citation coverage.
**Verifica:** test mirati 140/0/0/0; suite Engine completa 781/0/0/0; roadmap audit, schema planner, execution guardrails e diff-check passano. I regressori attraversano `build_it_es_eu_pension_pro_rata`, verificano snapshot restituito/scritto, fail-closed su registry corrotto per Annex matched e non-relief, mismatch root/istituzione in entrambe le direzioni, nessun pro-rata o payer inference; citation v0.23 esplicito.
**Limite:** questo GO, preso isolatamente, non approvava il runtime v0.22; il successivo gate combinato V4.14w-g ha valutato runtime e regressioni insieme.

## Ultimo incremento runtime - V4.14w-e - Art. 57 v0.22 end-to-end fail-closed reconciliation

**Stato:** `done` per il controllo runtime esaminato nel gate combinato V4.14w-g; il precedente NO-GO exact-version v0.22 resta registrato come esito storico del pacchetto allora esaminato. v0.21 resta non approvata.
**Tipo:** `functional`, micro-incremento abilitante ai due P1 del NO-GO v0.21.
**Obiettivo:** validare registry e manifest prima di ogni esito (anche non-relief e Annex VIII); riconciliare durata, comparator, legislazione, autonomous-right e relief tra root e record della stessa istituzione.
**Scope:** Knowledge v0.22 → Rules → test sintetici end-to-end → Engine; mismatch o registry invalido producono `not_assessed + data_gaps`. Preservare hash/content/issuer/coverage v0.21, c14n-v4, Annex VIII fail-closed e non-inferenza payer.
**Gate:** test mirati 139/0/0/0; suite Engine completa 780/0/0/0. La review iniziale Sol/xhigh aveva dato NO-GO: regressioni non pubbliche e citation v0.22 non asserita. V4.14w-f ha aggiunto le regressioni richieste e la citation v0.23; il gate combinato esatto V4.14w-g ha poi dato GO limitato ai controlli runtime v0.22/c14n-v4 insieme alle regressioni pubbliche/citation v0.23. L'esito non cancella i verdetti storici v0.21/v0.22 né si estende oltre il pacchetto valutato.
**Fuori scope:** interpretazioni legali nuove, calcolo payer, sblocco di V4.14w/V4.14, accesso a dati reali. Contenuti reali restano in `family-office-workspace/`.

## Incremento corrente - V4.14w-g - Art. 57 runtime v0.22 exact-version gate

**Stato:** `done` — reviewer indipendente Sol/xhigh: GO limitato al pacchetto combinato runtime Rule Pack v0.22/c14n-v4 con regressioni e citation v0.23; nessun finding bloccante.
**Tipo:** `functional`, gate abilitante; nessuna modifica runtime prevista.
**Obiettivo:** ottenere un verdetto indipendente sull'esatto Rule Pack/runtime v0.22/c14n-v4 insieme alle regressioni pubbliche e citation v0.23, che non erano incluse nel precedente NO-GO.
**Scope:** review normativa Sol/xhigh di Knowledge v0.22/v0.23, Rule Pack e servizio runtime v0.22, test pubblici v0.23 e citation coverage; valutare fail-closed registry Annex/non-relief, cross-binding root/istituzione, output snapshot, pro-rata/payer non inferiti e coerenza c14n-v4. Suite parent 140/0/0/0 e 781/0/0/0 già riprodotta.
**Fuori scope:** modifiche a codice/regole/contratti, interpretazioni normative ulteriori, Annex production, dati personali o sblocco complessivo V4.14w/V4.14. GO/NO-GO si applica esclusivamente al pacchetto runtime/test esaminato.

**Verifica e limite:** parent 140 test mirati e suite Engine completa 781/0/0/0; audit roadmap, schema planner, execution guardrails e diff-check passano. Confermati fail-closed registry e binding root/istituzione, snapshot pubblico/data_gaps e assenza di pro-rata/payer inference. Restano fuori approvazione il catalogo Annex VIII production, conclusioni su diritto/payer individuali e lo sblocco complessivo V4.14w/V4.14 per gap ulteriori.


## Incremento corrente — V4.14w-b — Source-bound Art. 57 institutional evidence completion

**Stato:** `done` — GO limitato exact-version v0.25/c14n-v4 sul sample corretto; modulo Art.57 39 test OK e suite Engine 809/0/0/0. Dopo audit della sequenza, w-c è il prossimo predecessore incompleto; w-d resta subordinato a w-c.
**Tipo:** `functional`
**Obiettivo:** completare il binding delle liste di prove Art. 57(1) per istituto al registry verificato, mantenendo il Knowledge v0.24 immutato e la candidata tecnica v0.25/c14n-v4 priva di nuova semantica legale.
**Scope:** entrambe le liste `article_57_1_evidence.source_evidence_refs` e record `evidence_refs` devono risolvere univocamente nel registry verificato, con digest, issuer, copertura temporale, case/benefit, istituzioni e validità legislativa; aggiungere regressione pubblica coerente per il sample se un nuovo ciclo viene autorizzato.
**Fuori scope:** sblocco complessivo V4.14/V4.15, catalogo eseguibile Annex VIII, payer o istituzione competente inferiti, nuove regole nazionali, dati/casi personali, importi o date individuali.
**Gate:** GO limitato Sol/xhigh esatto a v0.25/c14n-v4, tutti gli 11 hash verificati; sample registry risolto e regressione public-builder mantiene Annex VIII e obbligo di pagamento `not_assessed`. Suite Engine 809 test, 0 failure/errori/skipped.
**Routing:** fo_implementer Terra/medium per il contratto tecnico già definito; fo_normative_reviewer Sol/xhigh come gate finale indipendente.

**Esito gate (2026-10-18):** reviewer `fo_normative_reviewer` Sol/xhigh concluso entro 5 minuti, read-only, dopo autorizzazione della directory temporanea `C:\Users\info\AppData\Local\Temp\fo-art57-v019-review`. NO-GO limitato a v0.19/c14n-v4. Finding P1: `resolved_source_refs` e le etichette di verifica accettano riferimenti arbitrari senza risoluzione contro un registry/evidenza con issuer, digest, contenuto e copertura; `article_57_1_relief_result` è un booleano non riconciliato con periodi/comparatore/diritto autonomo e non rappresenta correttamente gli esiti non-relief. Finding P2: il sample ha `legal_duration_for_article_57.source_segment_id` discordante dal digest/segmento source, generando un gap c14n spurio. Superati: traceability Reg. 987/2009 art. 47(4)-(7), c14n-v4, Annex VIII fail-closed, nessuna inferenza payer e review umana obbligatoria. Suite Engine 776/0/0/0; i conteggi non coprono i rilievi semantici. Per un nuovo ciclo correttivo serve autorizzazione distinta; V4.14w-b, V4.14 e V4.15 restano bloccate.

**Ripresa 2026-10-30:** w-a è stato chiuso con GO limitato esatto v0.24/c14n-v4. L'audit dell'intera sequenza conferma w-b come predecessore incompleto più antico, con dipendenze w-a e V4.14z-c soddisfatte; si procede a chiudere i residui tecnici v0.19 senza nuova semantica. GO indipendente post-implementazione e suite completa richiesti; V4.14w/V4.14 restano bloccati.

**Review exact-version 2026-10-31 — NO-GO limitato a w-b:** il reviewer ha verificato tutti gli hash. Restano non risolti contro il registry alcuni `article_57_1_evidence.source_evidence_refs` e `evidence_refs` dei record istituzionali, che al momento sono solo richiesti non vuoti. Gli altri tre finding w-b (relief/non-relief, digest sample, traceability Art. 47) risultano chiusi. La suite parent completa passa 805/0/0/0; il reviewer non ha potuto eseguire i test mirati per ACL/temp e ciò non è un pass. Nessun file runtime modificato. Il budget di due eventi (Terra implementazione audit, Sol review) è esaurito: serve nuova autorizzazione per fix e nuova review exact-version; w-c non selezionato.

**Autorizzazione correttiva (2026-10-31):** nuovo ciclo bounded autorizzato per chiudere il P1 sopra, con Knowledge/Rules → test sintetici → Engine, nuova suite completa e review exact-version. L'utente autorizza tre incrementi totali in ordine: w-b, w-c, w-d; non selezionare a valle finché ciascun predecessore non è `done`. Non modificare in-place il Knowledge v0.24 già revisionato da w-a: se la correzione cambia il pacchetto, creare versione successiva.

## Incremento precedente — V4.14w-a — Art. 57 evidence-binding runtime fail-closed slice

**Stato:** `done` — GO limitato esatto alla candidata runtime v0.24/c14n-v4 per V4.14w-a; nessun trasferimento a w-b o sblocco complessivo V4.14w/V4.14.
**Tipo:** `functional`
**Obiettivo verificabile:** correggere i rilievi runtime NO-GO di V4.14w sul binding del caso/beneficio coordinato, la coerenza dei record istituzionali e la validazione completa c14n-v4; mantenere Annex VIII `not_assessed + data_gaps` finché non esista un catalogo eseguibile completo e versionato.
**Scope:** contratto tecnico versionato derivato dal GO documentale limitato v0.2.2; prove e riferimenti di coordinamento espliciti, senza uguagliare identificativi nazionali; perimetro istituzionale distinto e fail-closed; Art. 57(3) coerente con i record e senza inferire l'istituto pagatore; verifica di tutti i parent/bound c14n-v4; fixture sintetiche; suite Engine completa e review normativa exact-version.
**Fuori scope:** catalogo Annex VIII eseguibile; nuovi esiti o interpretazioni normative; date/importi individuali; accesso o modifica a `family-office-workspace/`; completamento/sblocco complessivo V4.14 e V4.15.
**Dipendenza:** la specifica documentale V4.14z-c v0.2.2 ha GO limitato; tale GO non si trasferisce al runtime. V4.14w resta bloccata fino a implementazione e gate indipendente. Il catalogo Annex VIII disponibile resta documentale e non è usabile per match positivi o negativi.
**Gate:** suite mirata e completa Engine con esattamente 0 failure, 0 errori, 0 skipped; schema planner, roadmap audit, execution guardrails, diff-check; GO limitato della review normativa sulla precisa versione runtime. Un esito pending/NO-GO lascia il task in progress/blocked.
**Contratto runtime candidato esatto:** Art. 57 `v0.18`/`fo-art57-c14n-v4`. La root include riferimento all'istituzione locale e claim/benefit namespaced source-bound; `coordination_manifest` lega manifest/caso/beneficio/data; i record delle istituzioni ripetono i binding coordinati e mantengono distinti riferimenti nazionali. `institution_scope_evidence` è separata dall'elenco dei record e deve corrispondere al manifest e alla copertura procedurale. L'attestazione dell'ultimo Stato registra evento/data e prove, senza inferire pagatore. c14n-v4 valida esattamente un parent/bound. In assenza di catalogo machine-readable Annex VIII, match e non-match restano `not_assessed + data_gaps`.
**Stato gate (2026-10-18):** suite completa Engine 775 test, 0 failure/errori/skipped prima della review; il retry exact-version entro 5 minuti ha restituito `NO-GO` limitato. Finding: completezza ridotta a self-attestation/lista/evidenze generiche senza prova esplicita e verificata del perimetro, issuer e copertura; record per istituzione privi di periodi/durata/assenza di diritto autonomo con binding probatorio; last-State privo di condizioni/legislazione e prova comparativa della temporalità; Rule Pack senza traceability al Reg. 987/2009 art. 47. Restano confermati fail-closed Annex VIII, nessuna inferenza del payer e controlli c14n-v4. Un rerun mirato del reviewer non ha raggiunto le asserzioni perché la sandbox ha negato la scrittura nella directory temporanea. Nessun runtime approvato; V4.14 e V4.15 restano bloccate. Fix e nuovo gate richiedono nuova autorizzazione.

**Retry review exact-version (2026-10-18):** il reviewer conferma il `NO-GO` su `v0.18 / fo-art57-c14n-v4` nonostante il test mirato 28/28 passato dopo concessione dell'accesso temporaneo. Restano i finding su perimetro istituzionale source-bound, prove per ogni record Art. 57(1), comparabilità dell'ultimo Stato e traceability all'Art. 47 Reg. 987/2009. Nessuna modifica runtime; la suite completa 775/0/0/0 non è stata rilanciata in questo retry.

## Incremento completato — V4.15a — RITA V2 source and retirement-bridge readiness audit

## Dettaglio storico — V4.15a — RITA V2 source and retirement-bridge readiness audit

**Stato:** `done` — GO limitato alla specifica documentale RITA stream v0.1; nessun GO per Rules/Engine o V4.15
**Tipo:** `audit`
**Obiettivo verificabile:** stabilire, con fonte vigente e specifica esatta revisionata, se il servizio RITA V1 possa alimentare `retirement-bridge-timeline/v1` e definire il minimo contratto source-bound senza inferire eleggibilità, accettazione, pagamento o netto.
**Scope:** confronto tra Normattiva vigente, Knowledge RITA, Rule Pack `rita-rule-pack/v1`, servizio `rita-options/v1` e dipendenza V4.15; specifica dello stream come input già provato/accettato, con date, schedule, base lorda e gap fiscali/di fondo.
**Fuori scope:** runtime, Rule Pack eseguibile, fixture, eligibility o importi individuali, dati/workspace personale, sblocco di V4.14w/V4.14 o avvio del calcolo pensionistico complessivo.
**Dipendenze bloccanti per V4.15:** prerequisiti della timeline V4.14 non chiusi e RITA V2 non definita come contratto/versione eseguibile. V4.15 non parte finché tali prerequisiti non sono rivalutati dopo questo audit.
**Done quando:** candidata source-bound exact-version; review normativa indipendente con esito documentale; roadmap audit, schema planner, execution guardrails e `git diff --check` passano. Se la fonte o la procedura del fondo non supportano il contratto, registrare il gap/NO-GO e lasciare V4.15 bloccata.

### Candidate contract RITA stream v0.1

Il bridge consuma esclusivamente una RITA esplicitamente richiesta e accettata/documentata: non decide l'eleggibilità sulla base del solo snapshot RITA V1 e non assume che cessazione lavoro o domanda equivalgano ad accettazione. La fonte normativa vigente indica che la RITA decorre dall'accettazione della richiesta; la data di pagamento effettivo e la cadenza/importo dipendono dalle evidenze e procedure del fondo. La finestra va quindi associata a prova di accettazione, schedule/quote e montante oggetto della richiesta; il testo legale non fornisce al software uno schedule individuale.

Il record del bridge deve mantenere separati: `eligibility_status` (solo esito source-bound o `unknown`), `request_date`, `acceptance_date`, `scheduled_start/end`, date/importi effettivamente attestati, `gross_amount`/periodicità, `tax_status` e `net_amount` (solo se calcolati da regole fiscali indipendenti e dati adeguati), fondo/issuer, currency, source refs, coverage/as-of e data gaps. Il risultato di `rita-options/v1` è un'opzione lorda teorica, non una decisione del fondo né prova di pagamento; non è direttamente una RITA disponibile. Mancata prova di accettazione/schedule, conflitti o importi soltanto stimati mantengono il flusso non disponibile o non valutabile con `data_gaps`.

Fonte primaria verificata dal parent il 2026-10-18: D.Lgs. 252/2005, art. 11, Normattiva, testo in vigore dal 28-06-2026 al 31-12-2026, commi 4, 4-bis, 4-ter, 4-quater e 4-quinquies. La RITA decorre per legge dall'accettazione della richiesta e consiste nell'erogazione frazionata del montante richiesto fino all'età di vecchiaia; i commi 4-bis e 4-ter disciplinano il percorso per inoccupazione >24 mesi e il trattamento fiscale. Le modifiche della L. 199/2025 con decorrenze 2026 riguardano anche le nuove prestazioni del comma 3-bis, distinte dalla RITA. Fonte ufficiale: https://www.normattiva.it/atto/caricaDettaglioAtto?atto.articolo.numero=11&atto.codiceRedazionale=005G0278&atto.dataPubblicazioneGazzetta=2005-12-13&bloccoAggiornamentoBreadCrumb=true&classica=true&dataVigenza=09%2F09%2F2026&generaTabId=true&tipoDettaglio=singolavigenza&title=lbl.dettaglioAtto. La consultazione del parent non sostituisce la review indipendente. Nessun claim di certificazione/beneficio individuale.

**Esito review normativa exact-version (2026-10-18): GO limitato** alla sola specifica documentale RITA stream v0.1, Italia, D.Lgs. 252/2005 art. 11 nel periodo 28-06-2026–31-12-2026. Il reviewer indipendente conferma che richiesta e accettazione restano eventi distinti; `acceptance_date`, start programmato e primo pagamento attestato non vanno conflati. Requisiti, decorrenza e importo riferito al montante richiesto derivano dai commi 4–4-quinquies; prova, rate/calendario operativo e accredito individuale richiedono evidenze/procedure del fondo. I campi, provenance e `data_gaps` sono controlli software, non formati prescritti dalla legge. Il comma 3-bis disciplina prestazioni diverse, con proprie decorrenze transitorie (in generale 01-07-2026; l'erogazione frazionata quinquennale dal 31-10-2026). Nessun GO per eleggibilità individuale, Rule Pack, servizio, fiscalità/netto, fixture, runtime o avvio di V4.15. Regressioni da esigere nel futuro incremento eseguibile: snapshot completo senza accettazione; domanda/cessazione senza accettazione; accettazione senza schedule/montante; schedule confliggente o anteriore; RITA parziale/importi stimati; start distinto dal primo accredito; dati fiscali mancanti; esclusione del comma 3-bis. Fonte: D.Lgs. 252/2005 art. 11, Normattiva (link sopra).

## Incremento completato — V4.14z-c — Evidence-bound Art. 57 v0.2 contract clarification

**Stato:** `done`
**Tipo:** `audit`
**Obiettivo verificabile:** formulare la versione documentale v0.2 del contratto probatorio Art. 57 incorporando i finding exact-version sulla v0.1 e ottenere un nuovo gate normativo prima di qualsiasi fixture o runtime.
**Scope:** chiarire oggetto del coordinamento, base probatoria e criterio fail-closed per la completezza istituzionale, condizioni Art. 57(1)/(3), e determinazione distinta dell'istituzione pagatrice; fonti ufficiali e review esatta.
**Fuori scope:** modifiche a Knowledge/Rules/Engine eseguibili, calcoli, date o fixture; dati personali/workspace; classificazione di schemi reali Annex VIII; sblocco di V4.14w/14.
**Done quando:** v0.2.2 tratta gli identificativi e gli stati interni come controlli tecnici, distingue i diritti nazionali, specifica prove e gap senza attribuire formati alla legge, riceve review normativa exact-version e la suite completa Engine termina con 0 failure, errori e skipped. In caso di NO-GO o suite non valida, non si chiude.
**Esito review v0.2.1 (2026-10-18):** NO-GO limitato: `supported_complete` non basta a dimostrare che il set rappresenti tutte le istituzioni interessate ex art. 57(3). La correzione è stata applicata come candidata v0.2.2 e sottoposta a gate exact-version.

### Proposta architetturale candidata v0.1 — NO-GO probatorio

L'architetto raccomanda un manifest di coordinamento incorporato in uno schema root nuovo e versionato (es. contratto v0.18), evitando un evidence graph generalizzato. Questa è una scelta tecnica candidata, non un requisito attribuito alla normativa.

- **Manifest:** `manifest_ref`, `case_ref`, `coordinated_benefit_ref`, `contingency_date`, `issuer_institution_ref`, `as_of_date`, `completeness_status` (`attested_complete`/`not_assessed`), `institution_bindings[]`, `evidence_refs[]`.
- **Binding locale per istituzione:** `institution_ref`, `local_claim_ref` e `local_benefit_ref` con issuer/namespace/value e `binding_evidence_refs[]`. Gli ID nazionali possono differire; i record devono riferire lo stesso manifest e i propri riferimenti istituzionali. Root e record devono concordare su manifest, beneficio coordinato e data; gli schemi e le legislazioni nazionali restano distinti.
- **Completezza:** attestazione legata a caso, beneficio e data, con issuer e riferimenti probatori risolti; insieme canonico degli `institution_ref` identico ai record, senza duplicati, mancanti o extra. Cardinalità e booleani soli non provano la completezza; mismatch → `not_assessed + data_gaps`.
- **Art. 57(3):** rimpiazzare l'ordine numerico come scelta semantica con `last_state_attestation` contenente manifest, istituzione/Stato selezionati, condizioni soddisfatte (ternario) e prove separate di selezione/condizioni. Niente `max()`, indice-array o ordinamento lessicografico. Non derivare pagatore dall'attestazione senza gate normativo esplicito.
- **c14n-v4:** conservarne la versione; cardinalità esattamente 1 parent/1 bound e validazione integrale di chiavi, NFC, unicità, `period_ref`, unità, precisione, razionale ridotto non negativo, start/end nullable, digest e binding con segment/durata. Multi-bound futuro richiederebbe c14n-v5, non estensione silenziosa.
- **Annex VIII:** match solo con catalogo legato a ID/versione/digest/intervallo/copertura/evidenze e identità esatta dello schema; `not_matched` solo su catalogo completo nel periodo. Catalogo obsoleto/incompleto, validità o schema incerti → `not_assessed`; l'attuale snapshot documentale non prova match/non-match per il 2026.
- **Fixture sintetiche minime:** ID nazionali diversi con legame valido; ID coincidenti senza binding; record di altro caso/beneficio; istituzione mancante/extra/duplicata e attestazione su altra data; permutazione input invariata; last-state fuori set/prove mancanti; parent/bound aggiuntivo o incoerente e digest semantico invalido; catalogo Annex stale/incompleto, entry o intervallo errati e non-match senza completezza.
- **Gate normativo esatto richiesto prima dell'implementazione:** valutare prova del medesimo caso/beneficio, sufficienza dell'attestazione di completezza, ultimo Stato e suo eventuale rapporto col pagatore, semantica match/non-match e intervalli Annex. Nessuna prescrizione legale di ID tecnico viene presunta.

### Esito della review normativa exact-version

- **Claim coordinato — GO con chiarimento:** `coordinated_benefit_ref` deve indicare l'oggetto comune di coordinamento, non identità tra pretese/prestazioni nazionali; ciascuna istituzione applica la propria legislazione.
- **Completezza istituzionale — NO-GO:** la sola attestazione tecnica e la concordanza degli insiemi non provano esaustività. Definire un criterio verificabile basato, ad esempio, sul fascicolo e sulla distribuzione della contact institution, riscontri di trasmissione, risposte/periodi e riconciliazione con le informazioni del claimant; irrisolti possibili istituti o periodi mantengono `not_assessed + data_gaps`. È un controllo di evidenza del design, non un formato prescritto dal regolamento.
- **Art. 57(3) — NO-GO nella formulazione corrente:** attestare separatamente lo Stato le cui condizioni risultano soddisfatte per ultime, le condizioni nazionali rilevanti per ogni istituto e l'effetto di sollievo di tutti gli istituti. La scelta dello Stato non seleziona automaticamente l'istituto pagatore: serve determinazione separata e provata.
- **Annex VIII e c14n-v4 — GO solo come controlli tecnici:** nessun matching eseguibile senza catalogo completo/applicabile al periodo; cardinalità, canonicalizzazione e digest non sono obblighi normativi.
- **Limite comune:** `attested_complete` e `last_state_attestation` sono record interni; la loro presenza da sola non equivale a prova legale sufficiente né a una forma di attestazione richiesta dal diritto UE.
- **Esito del ciclo precedente:** V4.14z-b/v0.1 resta NO-GO nel suo ambito; il budget non si trasferisce a v0.2. Il nuovo incremento è autorizzato separatamente e mantiene un solo gate normativo pianificato.

### Contratto v0.2.2 — gate documentale concluso

`coordinated_benefit_ref` identifica soltanto l'oggetto comune della procedura di coordinamento pensionistico (persona/caso, rischio vecchiaia, finestra/data di riferimento e insieme di legislazioni da coordinare). Non asserisce identità di domanda nazionale, diritto, prestazione o importo: ogni istituzione decide secondo la legislazione che applica. I riferimenti locali rimangono namespaced per istituzione e collegati al manifest tramite evidenze della pratica e del flusso documentale.

La completezza non è un booleano auto-attestato. `completeness_assessment` è uno stato interno (`supported_complete` / `not_assessed`) con fonte, emittente, ambito, data, periodo di copertura e riferimenti risolvibili. Per poter usare `supported_complete`, la valutazione deve riconciliare almeno: (a) informazioni e istituti disponibili dichiarati dal claimant; (b) fascicolo/lista di distribuzione della contact institution che identifichi, per quel caso e ambito, l'insieme degli istituti coinvolti; (c) invii e riscontri di consegna agli istituti; (d) risposte degli istituti sui periodi rilevanti e, quando disponibili, decisioni/riepilogo; (e) istituti o periodi aggiunti da qualsiasi risposta successiva. Gli identificativi nazionali non si confrontano per uguaglianza: la risoluzione delle identità deve essere supportata da corrispondenza documentata. Set discordanti, fonti mancanti/materialmente non coperte o possibili istituti/periodi irrisolti implicano `not_assessed + data_gaps`. `supported_complete` significa solo che la copertura del caso risulta supportata dalle fonti esplicitamente esaminate alla data di valutazione; non prova una completezza assoluta né, da solo, che ricorrano i presupposti legali di “tutte le istituzioni interessate”. La base documentale e il criterio sono controlli prudenziali del software, non un fascicolo, certificato o standard imposto dal diritto UE.

Per la condizione “tutte le istituzioni interessate” di Art. 57(3) è richiesto un controllo separato `institution_scope_established`, con riferimento a una fonte probatoria del caso che dichiari esplicitamente il perimetro completo delle istituzioni considerate, la sua copertura temporale/procedurale e l'oggetto coordinato. Una lista di distribuzione, le sole risposte ricevute, o `supported_complete` non sostituiscono da soli tale prova. Il software non formula l'attestazione: un operatore deve verificare che la fonte sostenga davvero il perimetro dichiarato. Se la fonte non esplicita il perimetro completo, è in conflitto o non copre il caso/data, `institution_scope_established` resta `unknown` e il ramo 57(3) è `not_assessed + data_gaps`, anche se tutti i record presenti risultano riconciliati. Questo è un ulteriore guardrail prudenziale, non una certificazione né un formato stabilito dalla normativa; la valutazione resta limitata alle prove source-bound disponibili.

Per ogni istituto, il record Art. 57(1) mantiene la data di materializzazione del rischio, fonte e legislazione/schema applicati, periodi pertinenti e durata complessiva (da verificare inferiore a un anno), nonché l'esito distinto della verifica che considerando soltanto tali periodi non si acquisisce diritto secondo la legislazione nazionale. Il ramo Art. 57(3) richiede prima che sia supportato per il caso l'insieme degli istituti interessati e che le prove mostrino, per ciascuno, i presupposti del par. 1 e il conseguente sollievo; `supported_complete` da solo non autorizza un esito positivo ex 57(3). Se la copertura di tutti gli istituti interessati non è stabilita per il caso, il ramo è `not_assessed + data_gaps`. Il record dell'ultimo Stato conserva la legislazione e le condizioni nazionali applicabili e la prova dell'evento/data in cui tali condizioni sono risultate soddisfatte per ultime; non usa la data di decisione come surrogato della data di soddisfacimento, né l'indice/ordine dei record. Qualunque condizione ignota, conflitto o assenza di prova mantiene `not_assessed + data_gaps`.

La determinazione dell'istituzione competente segue separatamente i criteri applicabili, inclusa la definizione dell'art. 1(q), con evidenze riferite al caso. L'art. 57(3) indica la legislazione dello Stato membro pertinente, ma non seleziona da solo l'istituzione competente né identifica il soggetto materialmente esecutore del pagamento; quest'ultimo non è inferito dal campo relativo all'ultimo Stato.

Gli stati `supported_complete` e `last_state_assessment` sono etichette/record interni, non attestazioni legali o prova sufficiente per l'autorità. Il testo regolamentare richiede informazioni disponibili e disciplina il coordinamento tra contact institution e istituzioni interessate, ma non prescrive questi campi né il nostro specifico criterio documentale. I guardrail c14n-v4 e Annex VIII candidati restano controlli tecnici; nessun match eseguibile Annex VIII è introdotto da questa specifica.

**Prossimo slice condizionato al GO:** fixture sintetica del contratto, con fonte e identità simulate, istituzione mancante/extra e copertura incompleta; ramo 57(1) ignoto per un istituto; mancato sollievo di una sola istituzione; ultimo Stato senza prova della data di soddisfacimento; distinzione Stato, istituzione competente e soggetto pagatore; permutazione dell'ordine invariata. In caso di GO, implementazione separata e deterministica, poi suite completa Engine (0 failure/error/skip) e gate specialistici; nessun risultato individuale.

**Gate v0.2.2:** GO limitato alla specifica documentale, reviewer Sol/xhigh. Il reviewer conferma il controllo separato `institution_scope_established` con evidenza source-bound e fail-closed, oltre alla distinzione tra coordinamento UE e diritti nazionali, presupposti Art. 57(1)/(3) e soggetto pagatore. Chiarimento redazionale non bloccante: esplicitare la confrontabilità temporale tra Stati candidati per motivare quale soddisfa per ultimo le condizioni. Suite completa Engine: **775 test, 0 failure, 0 errori, 0 skipped**. Roadmap audit, schema planner, execution guardrails e `git diff --check` superati. Nessuna fixture, modifica runtime o approvazione di calcoli; V4.14w/V4.14 restano bloccate.

## Incremento completato — V4.14z-a — Art. 57 Regulation 988/2009 source-citation correction

**Stato:** `done`
**Tipo:** `functional`
**Obiettivo verificabile:** correggere il riferimento al Reg. 988/2009 che introduce l'art. 57(4), prima in Knowledge e poi nel Rule Pack, aggiungendo una regressione sul consumer. Nessun cambio di semantica o di risultati del calcolo.
**Scope:** addendum Knowledge versionato con fonte autentica; correggere i due riferimenti del Rule Pack da art. 1(27) ad art. 1(16); test sintetico sul caricamento/metadata del pack; verifica d'integrazione Engine.
**Fuori scope:** validità temporale completa Annex VIII, ordine delle istituzioni, match schemi, binding root, dati personali, calcolo di casi reali e sblocco di V4.14w/V4.14/V4.15.
**Test/verifiche:** test mirato 1/1 e suite Engine completa 775 test, 0 failure/errori/skipped; review normativa exact-version GO; roadmap audit, schema planner, guardrail e diff check passano.
**Stop:** se l'atto autentico non supporta la citazione, o il test richiede una modifica semantica, fermarsi e lasciare V4.14w blocked.
**Esito gate:** il reviewer ha dato GO alla versione esatta post-fix: frase Knowledge esplicitamente storica, due citazioni Rule Pack corrette ad art. 1(16), test regressione adeguato sul pack reale. Nessuna modifica semantica o ai calcoli. L'esito non sblocca V4.14w, che resta bloccata dai binding/prove del caso.

## Incremento storico — V4.14z — Art. 57(3) evidence-binding and root consistency contract audit

**Stato:** `completed`
**Tipo:** `audit`
**Obiettivo verificabile:** stabilire quali evidenze ufficiali sostengono il legame tra claim coordinato, beneficio/legislazione, istituzioni e record Art. 57(1)-(3); identificare ciò che le norme non prescrivono e mantenere i casi non dimostrabili come gap.

### Piano

1. Verificare sui testi EUR-Lex ufficiali Reg. 883/2004 artt. 1(p)-(q), 52, 57 e Reg. 987/2009 artt. 45-48, in particolare 46(1) e 47(4)-(7); distinguere testo autentico, consolidato e prassi amministrativa.
2. Riconciliare il processo claim/contact institution e le comunicazioni concorrenti con il bisogno tecnico di correlare le decisioni, senza inventare ID condivisi, uguaglianza tra identificativi nazionali, algoritmi root o ordinamenti non prescritti.
3. Valutare quali fonti dimostrano l'insieme completo delle istituzioni interessate, i singoli test Art. 57(1), l'effetto di esonero per tutte le istituzioni ex 57(3), e quale Stato soddisfa per ultimo le condizioni.
4. Usare il catalogo Annex VIII Part 2 V4.14y come snapshot documentale; non trasformarlo in match automatico senza identificazione source-bound dello schema concreto, versione applicabile e gate umano.
5. Sottoporre la specifica esatta a review normativa indipendente; se resta solo una scelta architetturale, formulare il trade-off preciso prima di coinvolgere l'architetto.

**Fuori scope:** modifiche a Rules/Engine/CLI, calcoli individuali, match di schemi reali, approvazione runtime e accesso al workspace.
**Test/verifiche:** review exact-version; audit roadmap; schema planner; execution guardrails; `git diff --check`. Suite completa Engine solo se il cambiamento tocca contratti o test.
**Stop:** ogni relazione o prova non prescritta/non disponibile resta `not_assessed + data_gaps`; V4.14w e la timeline restano bloccate.

### Risultato source-bound e review indipendente (2026-10-18)

- Reg. 883/2004 artt. 1(p)-(q), 52 e 57 identifica istituzioni/istituzioni competenti e disciplina i presupposti e l'effetto di coordinamento; non prescrive un identificativo software condiviso, l'uguaglianza degli ID nazionali, né un algoritmo di root/canonicalizzazione.
- Review indipendente al secondo tentativo con finestra estesa: **GO limitato** per il percorso probatorio amministrativo dello stesso claim tramite domanda/documenti inoltrati alle istituzioni, comunicazioni di periodi e decisioni, notifiche ex art. 47(7) e riepilogo dell'istituzione di contatto ex art. 48(1). La review distingue il caso speciale dell'art. 44(3).
- **NO-GO** a inferire dal percorso un ID software comune, uguaglianza tra ID nazionali, prova da sola della completezza globale delle istituzioni, algoritmo di coerenza root o ordinamento tecnico. Il set va corroborato col record claim/distribuzione dell'istituzione di contatto e riconciliato con le comunicazioni di periodi e decisioni; altrimenti resta un gap.
- Per Art. 57(3) restano necessarie prove source-bound del perimetro delle istituzioni interessate, dell'esito Art. 57(1) per ciascuna e dell'esonero di tutte; l'identificazione dello Stato le cui condizioni risultano soddisfatte per ultime non può derivare dall'ordine dei record in input.
- Reg. 988/2009, art. 1(16), conferma l'esclusione dell'art. 57 per gli schemi elencati in Annex VIII Part 2. Il catalogo V4.14y è solo documentale: senza identità dello schema/beneficio, legislazione, periodo e versione applicabile non è autorizzato un match eseguibile.
- Per ogni istituzione occorre provare legislazione e schema/beneficio applicabili, data di rischio, periodi pertinenti e durata inferiore a un anno, oltre all'esito nazionale considerando quei soli periodi (art. 57(1)). Art. 57(3) richiede che l'applicazione esoneri tutte le istituzioni e la prova dello Stato le cui condizioni sono soddisfatte per ultimo. L'ordine dei record non sostituisce la prova; se la sequenza non è dimostrabile, valutazione umana e gap esplicito.
- Finding sul Rule Pack: il riferimento a Reg. 988/2009 art. 1(27) è errato; l'inserimento autentico dell'art. 57(4) è art. 1(16). Correzione da pianificare seguendo Knowledge → Rules → Tests → Engine; nessuna modifica normativa implementata in questo audit.
- Review exact-version: nessuna approvazione di match automatico Annex VIII o runtime. I dati del caso reale rimangono `not_assessed + data_gaps`. Nessun trade-off architetturale emerso: intervento dell'architetto non richiesto.
- **Verifica finale:** suite Engine completa **774 test, 0 failure, 0 errori, 0 skipped**; roadmap audit, schema planner, execution guardrails e `git diff --check` superati. V4.14z chiude soltanto il proprio deliverable documentale; V4.14w/V4.14 restano bloccati.

Fonti primarie: [Reg. 883/2004 consolidato, artt. 1, 52 e 57](https://eur-lex.europa.eu/eli/reg/2004/883/2019-07-31/eng); [Reg. 987/2009 consolidato, artt. 45-48](https://eur-lex.europa.eu/eli/reg/2009/987/2018-01-01/eng); [Reg. 988/2009, art. 1(16)](https://eur-lex.europa.eu/eli/reg/2009/988/oj/eng).

## Incremento storico — V4.14a — Work-transition normative and contract audit

**Stato:** `blocked` — il diagnostico è stato eseguito, ma il criterio abilitante non è soddisfatto; V4.14 e V4.15 restano bloccate/non selezionabili
**Tipo:** `audit`
**Obiettivo:** verificare la coerenza source-bound della pipeline Work Transition e del retirement bridge prima di V4.15, senza modificare runtime, Rules o Knowledge.

### Verifiche e risultato (2026-10-18)

- Readiness e scenario rispettano lineage, provenance, basis gross/net, timeline mensile e fail-closed; le date di cessazione, entitlement e pagamento restano separate.
- Il percorso employment net/contributions non è completo: netto payroll, contributi dipendente, TFR/Fon.Te e precisione INPS restano `null + data_gaps` dove non supportati.
- V4.14 resta `blocked` dopo il NO-GO Art. 57; V4.15 non è selezionabile perché dipende da V4.14a/V4.14 e RITA V2 non è verificabile nel perimetro corrente.
- I tre rule pack contributivo/fiscali esclusi dal freshness gate non governano ancora un bridge gross/net end-to-end.
- Lo stream affitti non ha ancora un contratto source-bound per distinguere uso personale, locazione privata/occasionale, attività abituale-organizzata e impresa; eventuale AML/CRS/DAC deve restare `not_applicable` provato o `data_gap`.
- Review indipendente: **NO-GO limitato** alla chiusura abilitante e alla selezione di V4.15. Non è una conclusione individuale e non autorizza Rules/Engine.
- Test mirati: 61/61. Suite Engine completa fuori sandbox: **774 test, 0 failure, 0 errori, 0 skipped**. Roadmap audit, planner schema, execution guardrails e `git diff --check` sono gate di chiusura.

### Follow-up obbligatori

1. Mantenere V4.14w/V4.14 blocked e non emettere date o pagamenti dal bridge.
2. Definire e versionare i contratti mancanti per entitlement/payment, gross/net, RITA V2, rental classification e applicabilità AML/CRS/DAC.
3. Ripetere una review normativa/umana solo dopo che i gap sono stati trasformati in evidenze source-bound; quindi ricalcolare la selezione, senza saltare V4.15.

## Incremento corrente — V4.14y — Annex VIII Part 2 versioned catalogue and temporal ledger

**Stato:** `completed` — GO-after-fix esclusivamente documentale; V4.14w resta `blocked`, runtime non approvato
**Tipo:** `audit`
**Scope:** costruire e verificare un catalogo source-bound delle 23 entry/sub-entry testuali del consolidato Annex VIII Part 2, con ledger degli atti modificativi e confini di efficacia. Il catalogo è documentale e non eseguibile.

### Piano

1. Ricostruire per ogni entry testuale gli atti autentici GUUE di inserimento/modifica/sostituzione, gli identificativi CELEX/OJ e gli intervalli semiaperti; distinguere entry testuale da schema nazionale.
2. Riconciliare 15 intestazioni/23 entry-sub-entry del consolidato 2019; conservare le versioni storiche di Austria (a) e Svezia e tenere UK/SEE/Svizzera fuori dall'applicabilità operativa non verificata.
3. Review normativa evento 1/2 ha verificato catena/date e indicato correzioni puntuali; review exact-version evento 2/2 ha dato NO-GO pre-fix ma autorizzato esplicitamente GO-after-fix documentale dopo dieci correzioni finite, senza nuova review. Le dieci righe nominate sono state corrette.
4. Registrati i due Knowledge document e le fonti nel citation catalog; aggiornato il test del corpus da 16 a 18 documenti, mantenendo il gap previsto per altri documenti senza fonti.
5. Nessun match/no-match individuale o runtime; il catalogo resta candidato documentale, non regola eseguibile.

**Fuori scope:** Rules/Engine/calcoli, dati personali o casi individuali, approvazione runtime, V4.14a/V4.15 e la timeline pensionistica complessiva.

**Esito (2026-10-17):** GO-after-fix limitato al candidato documentale, secondo le correzioni finite autorizzate dal reviewer nell'evento 2/2; nessuna terza review. Citation index mirato 6/6 e suite completa Engine **774 test, 0 failure, 0 errori, 0 skipped**. Roadmap audit, schema planner, execution guardrails e `git diff --check` passano. Nessun runtime o rule pack è approvato; V4.14w resta `blocked`.

## Incremento bloccato — V4.14x — Art. 57(3) evidence-binding and Annex VIII Part 2 source audit

**Stato:** `blocked` — review evento 2 NO-GO limitato; la candidata v0.18 non contiene il catalogo completo né il ledger temporale entry-level.
**Tipo:** `audit`

La review conferma come corrette la sintesi di Art. 57 e Reg. 987/2009 art. 47, la catena degli atti identificata e il finding del rule pack (Reg. 988/2009 art. 1(16), non 1(27)). Restano da correggere nel futuro contratto: testo completo del §57(3), prova source-bound dell’ultimo Stato senza imporre algoritmo normativo, cardinalità c14n esattamente uno, distinzione tra 23 entry/sub-entry e schemi, e catalogo/ledger autentico. V4.14w resta bloccato.

## Incremento bloccato — V4.14w — Source-bound Art. 57 duration in the EU pension consumer

**Stato:** `blocked` — suite Engine 774/0/0/0; review normativa finale evento 11 NO-GO; budget di V4.14w esaurito, runtime non approvato
**Tipo:** `functional`
**Contratto normativo esatto:** Art. 57 `v0.17`, `fo-art57-c14n-v4`.

### Esito del ciclo correttivo finale (2026-10-17) — NO-GO

Il ciclo autorizzato ha usato l'evento 10 per la correzione e l'evento 11 per la review indipendente read-only. I moduli mirati passano 127/127; la suite Engine completa passa **774 test, 0 failure, 0 errori, 0 skipped**. Roadmap audit, schema planner, execution guardrails (`in_progress`, 11 eventi) e `git diff --check` passano.

Il reviewer finale dà **NO-GO**. P0: completezza istituzionale assente/null/mismatch non porta sempre `not_assessed + data_gaps`; i record Art. 57(3) non provano l'appartenenza allo stesso caso/beneficio coordinato né la coerenza del risultato root; `matched_scheme_entry` non è verificata contro un elenco versionato dell'Annex VIII. P1: la validazione c14n-v4 controlla solo il primo parent/bound e può ignorare bound successivi malformati. Il reviewer conferma invece root v0.17 e rifiuto di `schema_version`, grammatica transitoria completa/fail-closed, data del diritto autonomo legata al rischio root e rimozione del claim consumer di pagamento separato.

Il contratto attuale non definisce sufficientemente alcuni binding probatori: non si deve inventare uguaglianza tra identificativi nazionali né materializzare un match Annex senza la tabella/versione primaria. Tutti gli 11 eventi autorizzati a V4.14w sono esauriti. V4.14w resta `blocked`; runtime non approvato. Il nuovo micro-incremento V4.14x non lo sblocca.

### Riesecuzione e review fallback precedente (2026-10-17) — NO-GO

Il test CLI `test_main_planning_it_es_eu_pension_build_uses_default_theoretical_snapshot` inizialmente falliva perché il sample Art. 57 non includeva i nuovi root bindings/versione Annex; aggiornato il fixture sintetico al contratto corrente e al rule pack, il test passa 1/1. Suite Engine completa: **772 test, 0 failure, 0 errori, 0 skipped**. Roadmap audit, schema planner, execution guardrails (`in_progress`, 9 eventi) e `git diff --check` passano.

La review indipendente fallback ha dato **NO-GO**. P0: grammar c14n-v4 incompleta (accettazione di `schema_version` al root, transitorio ridotto e `null` che solleva eccezione, rischio autonomo non legato alla data root); record Art. 57(3) e completezza istituzionale non legati a un insieme coerente di benefici/legislazioni. P1: data/versione Annex non legata alla data di rischio; manca `matched_scheme_entry`, lo stato di match ammette stringhe arbitrarie e la chiave di prova non segue il contratto. La review ha verificato che il claim consumer generale di pagamento separato non è più presente. Il reviewer non ha modificato file; ha indicato che i test mirati nella propria sessione erano bloccati da ACL, ma la suite completa è stata eseguita dal parent e passa.

L'evento 9 è stato seguito dal ciclo 10/11 descritto sopra; i budget autorizzati sono esauriti. Non usare il consumer per decisioni pensionistiche.

### Ciclo correttivo autorizzato (2026-10-17) — concluso con NO-GO

Il `procedi` ha autorizzato esattamente gli eventi 10 `fo_implementer` e 11 `fo_normative_reviewer` indipendente, read-only, massimo 5 minuti. Entrambi conclusi; esito normativo finale NO-GO come sopra. Nessuna modifica ulteriore è autorizzata senza nuovo consenso.

### Obiettivo e piano

Rimuovere il predicato eseguibile basato su `spain_months < 12` nel consumer UE Art. 57 e sostituirlo con dati source-bound deterministici coerenti con il contratto v0.17. Ordine obbligatorio: verificare/aggiornare Knowledge con fonte e periodo; versionare il rule pack; aggiungere fixture/test sintetici per confini, unknown e interazioni; integrare il consumer Engine. Nessuna conversione normativa viene inventata e nessun mese di calendario sostituisce la durata legale.

Il percorso deve restare fail-closed: senza schema/legge/versione, periodi pertinenti/unità/base, durata e comparatore, diritto autonomo nazionale, stato Allegato VIII o insieme delle istituzioni sufficientemente provati, produrre `not_assessed + data_gaps`; mai assumere 12 mesi, zero, esenzione o pagatore. Separare eligibility nazionale, eccezione art. 57, inclusione ex 57(2) nel teorico, pro-rata downstream e obbligo/pagatore ex 57(1)/(3). `human_review_required: true` resta invariato.

**Fuori scope:** ricerca della prima eligibility mensile spagnola, percorso italiano pre-1996, reducer della prima data IT/ES/UE, decorrenza/riconoscimento/pagamento, importi individuali, CLI/workspace e dati personali. Anche a chiusura V4.14w la timeline complessiva V4.14 resta `blocked` finché gli altri percorsi non sono valutati.

**Test:** durata `<`, `=` e `>` un anno; mesi civili non equivalenti alla durata legale; ogni predicato isolato; schema Allegato VIII `true/false/unknown`; overlap/conversione ignoti; tutte le istituzioni esonerate e last-state mancante; mismatch v0.17/c14n-v4 e rifiuto degli esempi legacy v0.16/c14n-v3; invarianti output separati.

**Gate:** test mirati, suite completa Engine con 0 failure/errori/skipped, review normativa post-implementazione exact-version, audit roadmap, planner schema, guardrail e `git diff --check`. In caso di dato o ramo non supportato, mantenere `not_assessed + data_gaps`, non ampliare lo scope.

### Esito della verifica V4.14w (2026-10-16) — NO-GO, incremento aperto

I 21 test mirati passano fuori sandbox; `py_compile` e `git diff --check` passano. La suite Engine completa ha eseguito 766 test ma ha 3 failure e 5 errori: il consumer coordinamento legacy richiede ancora il vecchio campo `article_57_under_one_year`, mentre i fixture/consumer downstream senza assessment source-bound ora diventano `blocked_missing_inputs`. La suite non soddisfa il gate e nessun failure è waivato.

La review normativa indipendente sul diff esatto ha dato **NO-GO limitato**. Blocker principali: confronto razionale errato (confronto lessicografico invece che per cross-multiplication); hash di durata non equivale a validazione c14n-v4 completa né lega la durata al preimage; mancano binding obbligatori di giurisdizione, beneficio, schema, legislazione/versione e validità/transitorio; Art. 57(3) si basa su aggregati non derivati e può inventare il payer; short-circuit ternario non conforme; il pack non include la provenienza autentica/versionata del Reg. 988/2009 per Allegato VIII; test insufficienti rispetto al contratto esatto. Nessuna review successiva o modifica correttiva è autorizzata implicitamente da questo NO-GO. V4.14w resta `in_progress`; il consumer non va usato per decisioni pensionistiche.

### Riesecuzione dopo il ciclo correttivo (2026-10-16)

Risolti i 5 errori del consumer legacy migrando la validazione al blocco `article_57_source_bound`; corretta la comparazione razionale con cross-multiplication e aggiunta regressione `2/3 < 1`. Aggiornate le sole fixture sintetiche downstream con assessment Art. 57 source-bound; corretto l'hash del sample in base al preimage. Moduli mirati: 37 test OK; test CLI del sample: 1 OK; suite Engine completa: **768 test, 0 failure, 0 errori, 0 skipped**. Il NO-GO precedente vincola il diff allora esaminato e non è superato da questi test: il runtime resta non approvato e V4.14w resta `in_progress` finché una nuova review normativa exact-version non verifica le correzioni e i finding residui.

### Review normativa exact-version post-fix (2026-10-16) — NO-GO

Il quarto e ultimo evento di delega autorizzato dall'utente ha esaminato in sola lettura il diff corrente e ha confermato la correzione del confronto razionale, ma **non** ha approvato l'implementazione. Restano bloccanti: (P0) validazione grammaticale e binding semantico c14n-v4 incompleti, inclusi razionali booleani/negativi; (P0) pagatore Art. 57(3) basato su aggregati dichiarati anziché record istituzionali verificati; (P1) ordering non sempre fail-closed; (P1) provenance del Reg. 988/2009 e versione applicabile dell'Allegato VIII assenti dal rule pack; (P1) il secondo consumer può ancora affermare un pagamento non dimostrato. Copertura insufficiente per date, record, input malformati e rami negativi.

La delega autorizzata è esaurita. V4.14w resta `in_progress`; nessuna decisione individuale o runtime può basarsi sull'implementazione. Un ulteriore ciclo di correzione/review richiede nuova autorizzazione esplicita. Fonti citate dal reviewer: [Reg. 883/2004, Art. 57](https://eur-lex.europa.eu/eli/reg/2004/883/2019-07-31/eng), [Reg. 988/2009](https://eur-lex.europa.eu/eli/reg/2009/988/oj/eng), [Reg. 987/2009, artt. 12–13](https://eur-lex.europa.eu/eli/reg/2009/987/2018-01-01/eng).

### Secondo ciclo correttivo e review finale (2026-10-16) — NO-GO

Il ciclo autorizzato con “procedi” ha usato l'evento 5 per implementazione e l'evento 6 per review normativa. I test mirati sono 39/39. La suite completa ha inizialmente trovato un test di freshness che valutava al 13 ottobre una fonte correttamente verificata il 16 ottobre; è stato aggiornato solo l'`as_of` del test, senza retrodatare la fonte. Riesecuzione completa: **770 test, 0 failure, 0 errori, 0 skipped**.

Il reviewer conferma miglioramenti su binding duration-mode, validazione dei razionali, uso dei record istituzionali e provenance Reg. 988/2009, ma dà **NO-GO** perché: (P0) il consumer non implementa la grammar c14n-v4 completa né i root bindings di Stato, beneficio, schema, istituzione, legislazione/versione, validità, risk/assessment date e transitorio; (P0) per Art. 57(3) non è dimostrata la completezza di tutte le istituzioni interessate e gli esiti/order/evidenze non sono sufficientemente legati a beneficio e legislazione; (P1) le date di rischio e applicabilità Annex sono controllate solo per truthiness e non contro formato/validità del pack; (P1) il pack non materializza la versione/data applicabile dell'Allegato VIII e il runtime accetta stringhe arbitrarie; (P1) il consumer esporta ancora `separate_payment_by_country: true` senza assessment Art. 57. Mancano inoltre regressioni avverse per NFC, date, insiemi multi-istituzione, mismatch Annex e assenza totale di claim di pagamento.

Tutti i sei eventi del budget sono esauriti. V4.14w resta `in_progress`, il runtime non è approvato; ulteriori correzioni e review richiedono una nuova autorizzazione esplicita. L'esito completo e i riferimenti puntuali sono nella review finale del 2026-10-16 e nel planner; nessun dato individuale è stato usato.

## Incremento completato — V4.14v — Art. 57 source-bound duration implementation authorization gate

**Stato:** `done` — GO limitato pre-implementazione sulla sola specifica v0.17; runtime escluso
**Tipo:** `audit`
**Versione esatta sotto review:** contratto Art. 57 `v0.17` in questo documento, sezione “Contratto v0.17 — numeri esatti e revisione umana obbligatoria”.

### Obiettivo e piano

Rimuovere il blocker eseguibile più circoscritto di V4.14: il rule pack UE mantiene `less_than_one_year_threshold_months: 12`, mentre il contratto v0.17 documenta durata assicurativa legalmente pertinente, unità source-bound e conversioni solo per scopo. La review indipendente deve stabilire se il contratto v0.17 è normativamente sufficiente come base per un successivo slice d'implementazione e se separa correttamente eligibility, diritto autonomo, inclusione nel teorico/pro-rata e obbligo di pagamento.

Il gate è unicamente read-only sulla versione esatta v0.17, con fonti primarie EUR-Lex e timebox massimo di 5 minuti. Include la pertinenza di periodi, unità/conversioni e overlap (Reg. 987/2009 artt. 12-13), diritto nazionale autonomo, Allegato VIII parte 2 e coordinamento inter-istituzionale ex art. 57(3). Esclude qualsiasi patch o approvazione automatica di Knowledge, Rules, Tests, Engine, CLI o runtime.

Dipendenze documentali: V4.14k/l/m/n/o/u `done`. V4.14 resta `blocked`; V4.14a e V4.15 non sono selezionabili finché il prerequisito non è rimosso.

**Esito review (2026-10-16): GO limitato pre-implementazione** sulla sola specifica v0.17/c14n-v4. È sufficientemente determinata per pianificare il futuro slice che rimuove il threshold `12`; nessuna approvazione di Knowledge/Rules/Tests/Engine o runtime. Il reviewer prescrive test che rifiutino i campioni legacy v0.16/c14n-v3 e conferma come blocker attuale il threshold nel pack/service/test.

**Chiusura verificata (2026-10-16):** suite Engine completa 762 test, 0 failure, 0 errori, 0 skipped; roadmap audit, planner schema, execution guardrails e `git diff --check` passano. Review exact-version v0.17 dà GO limitato pre-implementazione. Per il runtime è stato aperto il task envelope separato V4.14w, in ordine Knowledge → Rules → Tests → Engine. V4.14 resta blocked nel suo complesso.

## Incremento completato — V4.14u — Spanish eligibility temporal applicability and Annex VIII exclusions

**Stato:** `done` — audit documentale chiuso con GO limitato sulla versione v8 esatta; nessuna approvazione runtime
**Tipo:** `audit`
**Versione candidata esatta:** `spanish-first-eligibility-contract/v8`

Il terzo evento autorizzato dall'utente è stato usato per la review read-only v8: `fo_normative_reviewer`, conclusa entro 5 minuti. Nessun quarto evento, retry o v9 è autorizzato; l'esito non concede GO runtime.

### Contratto v8 proposto dopo NO-GO circoscritto v7

V4.14u preserva senza modifiche semantiche tutti i vincoli della v5 e aggiunge soltanto i due caveat del reviewer: applicabilità scheme-specific dell'art. 57(4)/Allegato VIII, parte 2, e coordinamento temporale/transitorio attorno al 1° maggio 2010. Nessuna modifica a Knowledge/Rules/Tests/Engine, nessun rule pack eseguibile, importo, pro-rata o valutazione individuale.

#### Gate scheme-specific — Reg. 883/2004 art. 57(4)

Prima di applicare qualsiasi ramo dell'art. 57(1)-(3), il dossier identifica in modo source-bound Stato, istituzione, regime specifico, prestazione/rischio e versione normativa applicabile alla data del fatto rilevante. Verifica quindi se quello specifico schema/prestazione ricade nell'Allegato VIII, parte 2, nella versione efficace per la valutazione. Non basta il nome del Paese, la categoria generica “old-age pension” o l'inclusione in Allegato VIII parte 1.

- Se l'inclusione in parte 2 è provata, l'art. 57 non si applica a quello schema: nessuna esenzione <1 anno o fallback basati su art. 57(1)-(3) per tale schema. La conseguenza sull'art. 51(3) non viene risolta per analogia: se la condizione non è determinabile indipendentemente dal rinvio all'art. 57, `not_assessed` + `data_gaps`.
- Se l'esclusione è provata attraverso la versione ufficiale completa dell'Allegato pertinente, il dossier può proseguire con la truth table v5, sempre subordinata agli altri requisiti.
- Se versione, schema o classificazione della prestazione mancano/sono ambigui, esito `not_assessed` + gap; non presumere che art. 57 sia applicabile o escluso.

Art. 57(4) e art. 52(5) non sono intercambiabili: il primo esclude l'intero art. 57 per gli schemi elencati; il secondo disciplina la non-applicazione del calcolo pro-rata per i medesimi schemi. La v8 non decide in astratto quali prestazioni spagnole o italiane siano incluse: richiede classificazione puntuale e fonte versionata.

#### Ambito temporale e disposizioni transitorie

Il Reg. 987/2009 art. 97 fissa l'entrata in vigore al 01/05/2010; il Reg. 988/2009 art. 2 ne coordina l'applicazione con l'entrata in vigore del regolamento di attuazione. Le relazioni EUR-Lex indicano il 01/05/2010 come data di sostituzione dell'art. 51(3) e di inserimento dell'art. 57(4). Il testo sostitutivo del 51(3) non può essere retrodatato automaticamente.

Il selettore temporale non usa il solo anno del periodo assicurativo né una regola binaria “prima = vecchio regolamento / dopo = nuovo regolamento”. Reg. 883/2004 art. 87(1)-(3),(5)-(7) e Reg. 987/2009 artt. 93-94 impongono di distinguere periodo/prestazione, contingenza, domanda e stato della liquidazione/revisione. Per ciascuno Stato interessato si registra la data di applicazione e la versione di Reg. 883/2004/988/2009/987/2009 e degli Allegati. La matrice minima è:

| Caso documentato | Regola di transizione da applicare | Output del contratto |
|---|---|---|
| Periodo di prestazione anteriore alla data d'applicazione | Art. 87(1): nessun diritto sotto il Reg. 883/2004 per il tratto anteriore | Separare quel tratto; non estendere a ritroso il testo modificato |
| Periodi assicurativi anteriori usati per un diritto maturato nel regime nuovo | Art. 87(2): i periodi anteriori sono presi in considerazione per determinare i diritti secondo il regolamento | Periodi ammessi come evidenza, ma non sono da soli il selettore della norma sul fatto causante |
| Contingenza anteriore, valutazione/diritto nel regime nuovo | Art. 87(3), fatto salvo il par. 1: può sorgere un diritto secondo il regolamento anche se la contingenza è precedente | Valutare le condizioni del nuovo regime per il periodo consentito; nessun esito automatico dalla sola data della contingenza |
| Contingenza anteriore alla data d'applicazione **e** domanda non liquidata prima di quella data **e** prestazioni dovute per un periodo anteriore | Tutte e tre le condizioni cumulative dell'art. 94(1) Reg. 987/2009: doppia liquidazione; Reg. 1408/71/accordi per il tratto anteriore e regolamento di base per il tratto dalla data d'applicazione; salvaguardia dell'importo più alto | Registrare i due segmenti normativi solo se l'intera congiunzione è provata; il confronto/importo non viene calcolato qui. Se un predicato manca o è ignoto, non attivare il ramo; gap se la prova è insufficiente |
| Pensione già attribuita prima e persona richiede revisione ai sensi dell'art. 87(5) | Art. 87(5)-(7): revisione su richiesta; entro due anni, effetto dalla data d'applicazione; oltre due anni, effetto dalla richiesta soltanto se il diritto non è decaduto/prescritto secondo legge documentata, salva norma nazionale più favorevole | Registrare data richiesta, confine dei due anni e fonte sullo stato del diritto. Se prescrizione/decadenza o legge applicabile non determinabile: `not_assessed` + `data_gaps`; nessun importo |
| Domanda qualificata di invalidità, vecchiaia o superstiti presentata dal giorno d'applicazione, per una stessa contingenza per cui una o più pensioni erano già state attribuite prima | Art. 94(2) Reg. 987/2009: la nuova domanda attiva il riesame d'ufficio secondo il regolamento di base; il riesame non può ridurre l'importo già attribuito | Separare l'evento di domanda dal riesame su richiesta ex art. 87(5); niente riesame spontaneo senza domanda qualificata e niente calcolo comparativo |
| Stato/data/award status o presupposti di transizione mancanti; sospensione per nazionalità/residenza o altro ramo transitorio non modellato | Verifica delle disposizioni specifiche (incluso art. 87(4) se pertinente) necessaria | `not_assessed` + `data_gaps`; niente default o conclusione individuale |

La matrice non equipara data dei periodi, contingenza, domanda, award status e decorrenza. Gli artt. 87(5) e 94(2) sono trigger distinti: richiesta di revisione personale vs nuova domanda che impone un riesame d'ufficio. Per i rami che richiedono importi o determinazioni amministrative l'output resta non calcolato. Nessuna norma è applicata retroattivamente per analogia. Se una condizione transitoria, versione dell'Allegato, stato di liquidazione, legge applicabile o data di applicazione territoriale non è determinabile: `not_assessed` + gap.

#### Regressioni contrattuali sintetiche richieste

1. Schema/prestazione presente in Allegato VIII parte 2 nella versione applicabile: art. 57 interamente disattivato, pur con durata <1 anno; non usare il fallback 57(3).
2. Schema non presente in parte 2, con prova completa: art. 57(1)-(3) disponibile secondo la v5. Inclusione solo in parte 1 o in art. 52(4) non equivale a esclusione ex 57(4).
3. Paese noto ma regime/prestazione o versione Annex ignoti: `not_assessed` + gap; nessun default.
4. Verificare a cavallo del 30/04/2010 e 01/05/2010 la decorrenza e l'applicazione degli artt. 51(3), 57(4) e dell'Allegato, distinguendo periodi/prestazione, contingenza, domanda e data applicativa nello Stato.
5. Coprire art. 87(1)-(3): prestazione per periodo anteriore; periodi contributivi anteriori conteggiati nel regime nuovo; contingenza anteriore valutata nel regime nuovo.
6. Coprire art. 94(1) con test indipendenti per ciascun predicato e combinazione: contingenza pre-data, domanda non liquidata, prestazione dovuta per periodo pre-data; solo la congiunzione attiva i due segmenti. Variare contingenza pre/post con domanda altrimenti identica.
7. Distinguere art. 87(5) revisione su richiesta da art. 94(2) nuovo claim che attiva riesame d'ufficio per prestazione precedentemente attribuita; testare evento-trigger e non-riduzione senza calcolo d'importo.
8. Art. 87(6)-(7): data esattamente al confine dei due anni, appena prima/dopo; per il ramo oltre termine provare diritto non decaduto/prescritto e legge applicabile, altrimenti `not_assessed` + gap.
9. Data/Stato/award status non provati, o invocazione di accordo bilaterale/deroga senza fonte: `not_assessed` + gap; conservare Annex VIII parte 2 true/false/unknown.
10. Conservare i test v5 su art. 57(1)-(3), LGSS, evidence coverage, multi-path, `human_review_required: true` e separazione eligibility/amount.

#### Fonti primarie e perimetro del gate

Verifica fonti iniziale: 2026-10-16. [Reg. 883/2004, EUR-Lex — artt. 57, 87, 91 e cronologia di modifica degli Allegati](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32004R0883); [Reg. 988/2009, atto autentico — sostituzione art. 51(3), aggiunta artt. 52(5)/57(4) e art. 2](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32009R0988); [Reg. 987/2009, atto autentico — artt. 93-94 e 97](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32009R0987); [Reg. 988/2009, testo DOUE autentico, modifica Allegato VIII](https://eur-lex.europa.eu/eli/reg/2009/988/oj/eng/pdf). La versione completa dell'Allegato VIII e le modifiche ufficiali intervenute dopo la sua sostituzione devono essere ricostruite per la data e per lo schema concreto; una pagina consolidata o una lista parziale non certifica l'assenza di una voce.

Il gate normativo read-only v7 del 2026-10-16 ha dato **NO-GO limitato**; i finding bounded sono recepiti nella v8. La review indipendente v8 ha dato **GO limitato**: conferma la congiunzione art. 94(1), la distinzione art. 87(5)/94(2), la cautela art. 87(7), il gate scheme-specific art. 57(4)/Allegato VIII parte 2 e la matrice temporale. Confermate le regressioni contrattuali richieste. Non sono valutati schemi nazionali concreti, SEE/Svizzera, casi individuali, importi o effetti economici. Fuori scope e non approvati Knowledge/Rules/Tests/Engine, codice, calcoli e runtime.

### Verifica V4.14u

**Chiusura verificata (2026-10-16):** review indipendente esatta v8 conclusa con GO limitato entro 5 minuti; suite Engine completa 762 test, 0 failure, 0 errori, 0 skipped (ultima esecuzione completa); roadmap audit, schema planner, execution guardrails e `git diff --check` passano. V4.14u è `done` come audit documentale. I GO/NO-GO di questo incremento non approvano né sbloccano calcoli o runtime; V4.14v è il prossimo gate abilitante.

## Incremento completato — V4.14t — Spanish date-level contract v5 after normative NO-GO

**Stato:** `done` — audit documentale concluso con GO limitato alla specifica v5; nessuna approvazione runtime
**Tipo:** `audit`
**Versione candidata esatta:** `spanish-first-eligibility-contract/v5`

### Specifica v5 proposta

V4.14t aggiorna il solo contratto documentale per il possibile primo hecho causante di pensione contributiva ordinaria spagnola nel solo Régimen General. Mantiene i contratti precedenti non contestati, inclusi `applicant_intent` e la derivazione del path, e recepisce i tre finding v4 senza modifiche a Knowledge/Rules/Tests/Engine, calcoli o dati personali. Nessun risultato equivale a riconoscimento o decorrenza economica.

#### Reg. 883/2004 artt. 51(3) e 57

Il record per ogni Stato/istituzione conserva i periodi certificati secondo la legislazione competente, data di materializzazione del rischio, rischio/prestazione, regime, prova e risposta istituzionale. Per art. 57 la macchina degli stati è:

1. Per ciascuna istituzione, determinare se i periodi compiuti sotto la sua legge e accreditati al materializzarsi del rischio durano **meno di un anno** e se, considerando soltanto quei periodi, non nasce alcun diritto secondo quella legge. Le due condizioni sono congiunte; esattamente un anno non soddisfa il primo test.
2. Se entrambe sono vere, la sola istituzione interessata non è obbligata a concedere una prestazione per quei periodi; l'esenzione non elimina i periodi dal coordinamento. Il Reg. 883/2004 art. 57(2) impone alle altre istituzioni interessate di considerarli per il solo calcolo previsto dall'art. 52(1)(b)(i), che resta fuori dal presente contratto di eligibility e non viene calcolato.
3. Valutare il fallback art. 57(3): se applicare l'esenzione lascerebbe **tutte** le istituzioni interessate libere da obblighi, il diritto è valutato soltanto secondo la legge dell'ultimo Stato le cui condizioni sono soddisfatte, come se tutti i periodi totalizzati secondo art. 6 e art. 51(1)-(2) fossero compiuti sotto tale legge. Il record deve provare l'insieme completo degli Stati interessati, le condizioni soddisfatte e l'ordine temporale. Predicato o comunicazione istituzionale mancante => `not_assessed` + `data_gaps`; non assumere né l'esenzione universale né lo Stato di fallback.

L'art. 51(3) non introduce un requisito generale di Allegato XI. Il predicato conserva: precedente soggezione/assicurazione nel regime nazionale in cui si valuta il requisito; alla data del rischio, assicurazione contro **lo stesso rischio** in un altro Stato membro, oppure, in assenza, prestazione dovuta per lo stesso rischio sotto la legge di un altro Stato. La condizione è considerata soddisfatta nei casi previsti dall'art. 57; questa deroga è una regola diretta art. 51(3)→57. Ogni ramo ha valore `true/false/unknown` e fonte. I rami art. 57 che dipendono da calcoli dell'importo art. 52(1)(b)(i) sono tracciati come dipendenza esterna non computata: se non si può determinare l'effetto sulla sola acquisizione del diritto senza calcolare importi, `not_assessed`, non una supposizione.

#### LGSS 205.1(b): unità source-bound

La norma primaria enuncia 15 anni complessivi e almeno 2 anni entro i 15 immediatamente precedenti il hecho causante, o entro la finestra ancorata alla cessazione dell'obbligo nei casi previsti; esclude la quota proporzionale delle paghe straordinarie. Le unità sono distinte dalla regola degli anni/mesi completi pertinente alla fascia d'età 205.1(a)/DT 7.

Per il contratto operativo, i periodi di carenza 205.1(b) sono rappresentati in **giorni effettivi accreditati**, senza trasformare frazioni in mesi/anni: `general_carence_15y` ha soglia operativa 5.475 giorni; `specific_carence_2_of_15` ha soglia operativa 730 giorni entro la finestra temporale applicabile. Si contano soltanto contributi effettivi o assimilati riconosciuti dalla legge, si escludono i giorni figurativi delle paghe extra e si applicano prima le regole legalmente rilevanti per part-time/fissi discontinui, periodi UE e sovrapposizioni. I giorni sono attribuiti alle date coperte dalla certificazione, non convertiti da un totale mensile/annuale privo di distribuzione.

Provenienza distinta: art. 205.1(b) e atti autentici BOE sono la base normativa; la pagina informativa ufficiale Seguridad Social espone la traduzione amministrativa in 5.475 giorni e il requisito specifico di due anni, mentre la conversione operativa di 730 giorni va citata come criterio amministrativo/giurisprudenziale e non come testo letterale dell'articolo. Se fonte, regime transitorio, modalità di contribuzione o classificazione dei giorni non consente di applicare univocamente le soglie, il ramo è `not_assessed` + gap. Nessuna inferenza per analogia dalla regola 205.1(a); ogni scostamento fra periodo civile e conteggio in giorni resta legato a fonte e versione. Non si valutano periodi privilegiati o eccezioni non modellati.

#### Dominio temporale e completezza

Campi ISO obbligatori: `search_lower_bound`, `search_upper_bound` (estremi inclusi e finiti), `as_of_date`, `evaluation_date` (generata dal sistema e non anteriore ad `as_of_date`), `evaluation_mode` (`actual` / `hypothetical`), `evidence_complete_through`, copertura per ciascuna famiglia di prove e `rule_pack_valid_from`/`rule_pack_valid_through`. Vincoli:

- `search_lower_bound <= search_upper_bound`; `as_of_date` non può essere successivo alla data di valutazione (`evaluation_date`). `evidence_complete_through <= as_of_date` e ogni record probatorio ha una data/versione verificabile.
- `evidence_complete_through` e le coperture di ogni famiglia devono arrivare almeno a `min(search_upper_bound, as_of_date)` e coprire senza lacune l'intersezione ricercata fino a tale cutoff; per ipotesi future, ogni scenario deve coprire dall'inizio del tratto post-cutoff fino a `search_upper_bound`.
- `actual`: `search_upper_bound <= as_of_date`; l'evidenza di ogni famiglia rilevante copre senza lacune l'intero intervallo richiesto e le regole applicabili coprono ogni data candidata. Solo una scansione completa così definita può restituire `no_candidate_in_complete_range`.
- `hypothetical`: l'intervallo può superare `as_of_date`, ma i fatti osservati sono limitati a tale data. Date successive richiedono assunzioni/scenari espliciti, deterministicamente versionati, con copertura fino a `search_upper_bound`; altrimenti condizioni future sono `unknown` e l'esito resta `not_assessed`. L'esito senza candidato è `no_candidate_in_complete_scenario`, mai il risultato storico `no_candidate_in_complete_range`.
- Il rule pack deve coprire l'intero intervallo con una validità dichiarata. Per date successive alla validità nota si può fornire solo uno scenario che dichiari esplicitamente la continuità ipotizzata della regola; nessuna norma futura è trattata come fatto.

La semantica multi-path resta: positivo se almeno un path compatibile è tutto `true`; scartabile solo se ciascun path ha almeno un `false` decisivo; `not_assessed` se nessun path è positivo e almeno uno può ancora esserlo. `unknown` su un path alternativo non blocca un path già provato. Ogni risposta mantiene lineage, lacune e `human_review_required: true`.

#### Test contrattuali richiesti

Art. 57: periodo inferiore/esattamente pari/superiore a un anno; con/senza diritto autonomo su quel periodo; singola e multipla istituzione esente; art. 57(2) indicato ma importo non calcolato; fallback art. 57(3) con tutti/alcuni Stati esenti, ultimo Stato le cui condizioni risultano soddisfatte e input istituzionale mancante; art. 51(3) stesso rischio, prestazione dovuta e rinvio art. 57 senza requisito Allegato XI inventato. LGSS: 5.474/5.475 e 729/730 giorni; 15y e 2/15 separati; paghe extra escluse; finestra 15 anni e anchor cessazione obbligo; date di accredito, sovrapposizioni, part-time/fisso discontinuo ed evidenza priva di granularità. Tempo: lower>upper, estremi inclusivi, cutoff dopo evaluation date, `actual` con upper>as_of rifiutato, `hypothetical` con/senza scenario completo, validità pack che non copre range, evidence coverage non continua, stato no-candidate storico vs scenario. Conservare la truth table multi-path, invalid-vs-gap e revisione umana della v4.

#### Fonti e autorizzazione del gate

Verifica fonti: 2026-10-16. [LGSS consolidata BOE aggiornata al 03/10/2026](https://www.boe.es/buscar/act.php?id=BOE-A-2015-11724&p=20261003&tn=0), art. 205.1(b), artt. 247 e disposizioni temporali pertinenti; [testo autentico di pubblicazione LGSS](https://boe.es/eli/es/rdlg/2015/10/30/8/dof/spa/pdf). Per l'applicazione operativa, [informazione ufficiale Seguridad Social sui periodi minimi](https://www.seg-social.es/wps/portal/wss/internet/Trabajadores/PrestacionesPensionesTrabajadores/10963/28393/28396/28472?changeLanguage=gl) (fonte amministrativa, non norma primaria); la verifica del criterio specifico 730 giorni deve considerare anche giurisprudenza pertinente, incluso TS, ECLI `ES:TS:2026:3239` (01/07/2026), senza estenderne la ratio oltre il caso deciso. [Reg. 883/2004, testo autentico DOUE](https://www.boe.es/doue/2004/166/L00001-00123.pdf), artt. 6, 51, 52, 57; [Reg. 988/2009, atto modificativo autentico](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32009R0988), che sostituisce l'art. 51(3) con il rinvio all'art. 57; [consolidato EUR-Lex al 31/07/2019](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02004R0883-20190731), da non confondere con gli atti autentici.

L'utente ha autorizzato il 2026-10-16 un solo nuovo gate normativo read-only sulla sola v5 esatta, bounded a 5 minuti. Nessun retry o gate sulla versione successiva senza nuova autorizzazione. Fuori scope Knowledge/Rules/Tests/Engine, rule pack, importi/pro-rata, riconoscimento, calcolo individuale e dati personali.

### Verifica V4.14t

Richiesti: review indipendente exact-version; suite Engine completa con 0 failure, 0 errori, 0 skipped; roadmap audit, schema planner, execution guardrails e diff check. NO-GO chiude l'audit documentale solo dopo verifiche riproducibili, senza approvare runtime; timeout o verifiche incomplete mantengono `in_progress`/`blocked`.

#### Esito review normativa indipendente — 2026-10-16

**GO limitato** esclusivamente per l'artefatto esatto `spanish-first-eligibility-contract/v5`. Il reviewer conferma la corretta recezione di Reg. 883/2004 artt. 51(3)/57 come modificato da Reg. 988/2009; la separazione fra testo LGSS 205.1(b) e unità operative 5.475/730 giorni, con 730 limitato a criterio operativo amministrativo/giurisprudenziale, non a conversione letterale della legge; e i vincoli temporali/evidence `actual`/`hypothetical`.

Limiti da preservare: (a) Reg. 883/2004 art. 57(4) esclude l'intero articolo per gli schemi elencati in Allegato VIII, parte 2; lo schema concreto va verificato e, se non determinabile, il risultato è `not_assessed`; (b) la modifica dell'art. 51(3) per Reg. 988/2009 opera dal 2010-05-01 ai sensi del suo art. 2 e Reg. 987/2009 art. 97; periodi precedenti richiedono versione normativa anteriore o `not_assessed`; (c) il criterio 730 giorni va applicato senza generalizzare oltre la ratio della STS 607/2026, ECLI `ES:TS:2026:3239`. Riferimenti: [Reg. 988/2009, atto EUR-Lex](https://eur-lex.europa.eu/legal-content/ES/TXT/HTML/?uri=CELEX:32009R0988), [Reg. 987/2009, art. 97](https://eur-lex.europa.eu/legal-content/es/TXT/?uri=CELEX:32009R0987), [STS 607/2026](https://www.poderjudicial.es/search/AN/openDocument/43237b3c96aebc4ea0a8778d75e36f0d/20260724). Il GO non approva Knowledge/Rules/Tests/Engine, rule pack, importi/pro-rata, riconoscimento o conclusioni individuali.

Verifiche: suite Engine `Ran 762 tests ... OK` (0 failure, 0 errori, 0 skipped); schema planner, roadmap audit, execution guardrails e diff check passano. V4.14t si chiude solo come audit documentale. V4.14u è il candidato successivo per formalizzare e testare questi due limiti (art. 57(4)/Allegato VIII e validità pre-01/05/2010); ogni nuovo gate normativo richiede autorizzazione utente separata.

### Prossimo incremento candidato — V4.14u

Precisare nel contratto e nei futuri test la non-applicabilità di art. 57 per gli schemi dell'Allegato VIII, parte 2, e il confine temporale 01/05/2010 della modifica dell'art. 51(3), incluse fonti storiche e fallback fail-closed. Nessun gate normativo successivo è autorizzato dal ciclo V4.14t.

---

## Incremento corrente — V4.14s — Spanish date-level contract v4 after normative NO-GO

**Stato:** `done` — audit documentale concluso con NO-GO limitato alla v4; nessuna approvazione runtime
**Tipo:** `audit`
**Versione candidata esatta:** `spanish-first-eligibility-contract/v4`

### Specifica v4 proposta

Il perimetro resta la ricerca giornaliera del primo hecho causante potenzialmente qualificante per la pensione contributiva ordinaria nel solo Régimen General. Il risultato è informativo, non un riconoscimento, una decorrenza economica o un importo. Il contratto è immutabile, versionato e source-bound.

#### Intento, path e domanda internazionale

`applicant_intent` è un input canonico scelto/confermato dalla persona, con provenienza, data e riferimento probatorio: indica se la persona propone una data per il caso generale dell'art. 3.1 o dichiara l'intento pertinente ai casi art. 3.2/3.3. È distinto da `article_3_path`, che resta derivato deterministamente da intento, fatti ed evidenze e non può essere scelto per far tornare una data. Intento mancante con schema valido produce `not_assessed` + `data_gaps`; intento contraddittorio con fatti o path produce `invalid_contract`.

Per una domanda presentata fuori dalla Spagna, `international_application_basis` deve identificare strumento, articolo/versione, intervallo di efficacia, Stato/autorità, termine applicabile e prove. La valutazione verifica esplicitamente ambito personale, materiale e temporale dello strumento per la persona e la domanda. Riferimento o predicati mancanti => `not_assessed` + gap; contraddizione o strumento fuori validità/inapplicabile dimostrato => `invalid_contract`/path non ammissibile, mai termine inventato. Per il percorso 3.1 restano distinti data di domanda e data candidata; per 3.2 vale la finestra propria del percorso.

#### Regole contributive con unità non intercambiabili

La regola degli anni/mesi completi si applica soltanto al periodo contributivo della fascia d'età previsto da LGSS art. 205.1(a) e DT 7. Le carenze di art. 205.1(b) — 15 anni complessivi e 2 anni nel periodo di riferimento — hanno verifiche autonome, rispettano la loro unità legale e non ereditano per analogia il troncamento anni/mesi della fascia d'età. L'implementazione futura deve modellare separatamente `age_band_contribution_period`, `general_carence_15y` e `specific_carence_2_of_15`; periodi parziali sono valutati secondo fonte e unità applicabile, non convertiti o arrotondati implicitamente. Resta distinto l'ancoraggio alla data del hecho causante o, quando previsto, alla cessazione dell'obbligo.

#### Coordinamento UE: diritto e computo

- Reg. 883/2004 art. 6 è la base per totalizzare periodi nella misura necessaria a stabilire il diritto; il diritto nazionale autonomo è valutato separatamente ai sensi dell'art. 52(1)(a).
- Art. 52(1)(b)-(5) riguarda il calcolo degli importi (teorico/pro-rata e confronto), qui fuori scope. Art. 50 riguarda liquidazione, differimento e riesame al maturare di diritti; non è la fonte normativa della totalizzazione.
- Art. 51(3) è applicabile solo se sono provati tutti i predicati: precedente assicurazione nel regime nazionale pertinente; al materializzarsi del rischio, assicurazione contro lo stesso rischio in un altro Stato membro oppure diritto a una prestazione per lo stesso rischio secondo la legislazione di tale Stato; applicazione dell'eventuale clausola dell'Allegato XI riferita all'art. 57. Il fascicolo conserva quale ramo e quali fonti provano ogni predicato. Un nome generico di status o di periodo non basta; predicato decisivo mancante => `not_assessed` + gap. Nessun importo o pro-rata è prodotto.

#### Dominio finito e verità fra path

Ogni richiesta include `search_lower_bound`, `search_upper_bound` e `as_of_date`; i limiti sono date valide, coerenti con `as_of_date` e definiscono un intervallo finito con estremi inclusi. L'assenza di `search_upper_bound` è input incompleto (`not_assessed` + gap), non ricerca illimitata. `no_candidate_in_complete_range` è ammesso solo quando l'intero intervallo è valutato e la copertura probatoria/normativa è completa.

Per ogni giorno si considerano tutti e soli i path compatibili, ciascuno con condizioni `true/false/unknown`. Il giorno è positivo (`potentially_eligible`) se almeno un path è interamente `true`, anche se un altro path contiene `unknown`. È scartabile solo se ogni path compatibile contiene almeno un `false` decisivo. Se nessun path è tutto `true` e almeno uno può ancora diventarlo, l'esito è `not_assessed` con gap; se tutti sono definitivamente falsi, si continua la scansione. Se il range finito è esaurito senza candidato e con valutazione completa, restituire `no_candidate_in_complete_range`; altrimenti non dichiarare completezza. Tutti gli esiti mantengono lineage e `human_review_required: true`.

#### Test contrattuali richiesti

Golden test per intento presente/mancante/contraddittorio e path derivato; base internazionale completa e valida, riferimento mancante, scaduto o fuori ambito personale/materiale; 205.1(a)/DT 7 con unità complete separato da 205.1(b) 15y e 2/15 con periodi frazionari secondo unità legale; ognuno dei predicati art. 51(3), rami alternativi stesso rischio/prestazione dovuta e clausola art. 57; errori di intervallo, upper bound mancante, as-of coerente e range completo senza candidato; truth table multi-path con (true+unknown), soli falsi decisivi, unknown potenzialmente vero, e range incompleto. Conservare i test già previsti per RD 453/2022, transitorio, DT 7, artt. 12-13 Reg. 987/2009, invalid-vs-gap e human review.

**Autorizzazione e limiti:** l'utente ha autorizzato il 2026-10-16 un solo ciclo e la review normativa read-only della v4 esatta, entro 5 minuti totali. Nessun retry/review ulteriore, modifica a Knowledge/Rules/Tests/Engine, calcolo individuale, accesso o copia di dati personali, implementazione runtime o GO d'uso sono autorizzati. Fonti primarie e consolidate BOE/EUR-Lex sono quelle elencate nella sezione storica V4.14r e restano vincolate alla validità temporale applicabile.

### Verifica e gate V4.14s

La review esatta v4, suite Engine completa, roadmap audit, validazione schema planner, execution guardrails e diff check sono richiesti. Un NO-GO chiude solo l'audit documentale se tutte le verifiche riproducibili passano; non approva la specifica per uso runtime. Timeout o verifiche incomplete mantengono lo stato non-`done`.

#### Esito review normativa indipendente — 2026-10-16

**NO-GO limitato** per l'esatta `spanish-first-eligibility-contract/v4`; nessuna review ulteriore è autorizzata dal ciclo corrente.

1. **Reg. 883/2004 artt. 51(3) e 57:** l'art. 51(3) rinvia direttamente all'art. 57 per la seconda alternativa, non a un'eventuale clausola dell'Allegato XI. Mancano condizioni e conseguenze deterministiche dell'art. 57(1)-(3): periodo inferiore a un anno, assenza di diritto autonomo su quel periodo, computo da parte delle altre istituzioni e fallback quando tutte sarebbero esonerate.
2. **LGSS art. 205.1(b):** la distinzione fra 205.1(a)/DT 7 e carenze 15y/2-of-15 è recepita, ma «unità legale» non definisce il trattamento source-bound dei periodi frazionari per queste ultime due carenze; i casi di confine restano ambigui.
3. **Dominio temporale:** i campi lower/upper/as-of e la truth table sono presenti, ma «coerenti con `as_of_date`» non stabilisce una relazione formale verificabile né il limite temporale dell'evidenza.

Il finding v3 su `applicant_intent` e base internazionale risulta recepito a livello documentale. Fonti reviewer: [Reg. 883/2004 consolidato EUR-Lex, artt. 51(3), 57](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02004R0883-20190731), [LGSS consolidata BOE, art. 205.1 e DT 7](https://www.boe.es/buscar/act.php?id=BOE-A-2015-11724&p=20261003&tn=0), [RD 453/2022, art. 3](https://www.boe.es/eli/es/rd/2022/06/14/453/dof/spa/pdf). Il NO-GO non approva runtime, Knowledge/Rules/Tests/Engine, rule pack o calcoli.

Verifica conclusiva: suite Engine completa `Ran 762 tests ... OK` (0 failure, 0 errori, 0 skipped); roadmap audit, schema planner, execution guardrails e diff check passano. V4.14s si chiude come audit documentale NO-GO, non come GO normativo o runtime. Il prossimo candidato documentale è V4.14t, limitato ai tre finding sopra; ogni nuova review normativa richiede autorizzazione utente separata.

### Prossimo incremento candidato — V4.14t

Correggere esclusivamente i tre finding residui della review v4: recepire direttamente il rinvio dell'art. 51(3) al Reg. 883/2004 art. 57 e formalizzare condizioni/fallback dei paragrafi 1-3; rendere source-bound e non ambiguo il trattamento dei periodi frazionari per LGSS 205.1(b), sia 15 anni sia 2/15; definire vincoli formali fra `search_lower_bound`, `search_upper_bound`, `as_of_date` e cutoff probatorio. Nessuna nuova review è autorizzata dal ciclo V4.14s.

---

## Incremento completato precedente — V4.14r — Spanish date-level contract v3 after normative NO-GO

**Stato:** `done` — NO-GO normativo limitato alla specifica documentale v3; nessun GO runtime
**Tipo:** `audit`
**Versione candidata esatta:** `spanish-first-eligibility-contract/v3`

### Specifica v3 proposta

Scopo strettamente documentale: specificare un contratto deterministico e source-bound per cercare giorno per giorno il primo fatto causante potenzialmente qualificante per la pensione contributiva ordinaria nel solo Régimen General. Il giorno è l'unità di valutazione, con eventuale mese solo come proiezione; si rispetta tuttavia la data legale dell'art. 3.2(a), ultimo giorno del mese nel caso rinviato dall'art. 46.4.c RD 84/1996. Non è un diritto riconosciuto, una decorrenza economica né una data di pagamento.

#### Record minimo e risultati

Il record immutabile `spanish-first-eligibility-contract/v3` contiene: `contract_schema_version`; `rule_pack_id` e `rule_pack_version`; intervallo di efficacia e fonti/autenticità; `application_mode` (`actual` / `hypothetical`); data reale di domanda o data di domanda ipotizzata; paese/autorità di presentazione e fonte del termine se fuori Spagna; percorso dell'art. 3; data proposta dall'interessato o evento/ancora che la determina; `hecho_causante_date` derivato; status, obbligo di cotizzare e cessazione di tale obbligo alla data pertinente; periodi nazionali/UE con intervallo e unità nativa, regime/legislazione, natura obbligatoria/volontaria, comunicazione istituzionale e riferimenti probatori; copertura storica della documentazione.

Enum canonico `article_3_path`: `3.1_general_choice`, `3.2.a_registered_cessation`, `3.2.b_transfer_abroad`, `3.2.c_forced_leave_public_office`, `3.2.d_special_convention_termination`, `3.2.e_unemployment_extinction_at_ordinary_age`, `3.3_continued_work_art214`. Il path è derivato da fatti/evidenze e volontà della persona, mai scelto liberamente per far tornare il giorno. Conflitti tra evento, status, path e date rendono il record `invalid_contract`; fatti o prove decisive mancanti con struttura valida danno `not_assessed` + `data_gaps`.

#### Derivazione fatto causante/domanda e transitorio

- **Art. 3.1:** la data indicata dalla persona nella domanda è il fatto causante solo se in quella data sono provati i requisiti; domanda nazionale e data indicata devono rispettare la finestra da tre mesi prima a tre mesi dopo, compresa la coincidenza. Domanda presentata all'estero in base a norma internazionale usa il termine della legislazione del paese di presentazione, che deve essere source-bound; se manca, `not_assessed`.
- **Art. 3.2(a):** da alta con cessazione dell'attività/condizione d'inclusione: fatto causante al giorno della baja conseguente alla cessazione; eccezioni religiosi iscritti al RETA e sistema agrario in inattività al giorno della baja; per il caso art. 46.4.c RD 84/1996 il giorno legale è l'ultimo del mese naturale del cessazione. La sola cessazione dell'obbligo di cotizzare non equivale a cessazione dell'alta.
- **Art. 3.2(b):** assimilada per trasferimento fuori Spagna al servizio di impresa spagnola; fatto causante alla cessazione del lavoro.
- **Art. 3.2(c):** assimilada per excedencia forzosa per carica pubblica incompatibile con il lavoro; fatto causante alla cessazione della carica/funzioni.
- **Art. 3.2(d):** perdita della condizione ed estinzione dei soli convenios speciali elencati; fatto causante alla loro estinzione.
- **Art. 3.2(e):** estinzione di prestazione/sussidio di disoccupazione, incluso quello per maggiori di 52 anni, per raggiungimento dell'età ordinaria applicabile; fatto causante al giorno di compimento dell'età.
- **Art. 3.2 comune:** domanda non prima dei tre mesi precedenti il fatto causante o in qualsiasi momento successivo; questo non determina gli effetti economici ex art. 4, che restano fuori scope.
- **Art. 3.3:** lavoro subordinato/autonomo mantenuto senza interruzione dopo il riconoscimento ai sensi di LGSS art. 214; la domanda va presentata nei tre mesi immediatamente precedenti la data indicata. Poiché il pack non approva il ramo di pensione compatibile col lavoro, il record lo classifica `not_assessed`/`scope_gap`, mai come percorso falso o data utile.

Applicabilità: il pack del RD 453/2022 copre domande dal 2022-06-16 (disposizione finale decima). Per domande da tale data, il fatto causante non può precedere il 2022-06-16, salvo i percorsi dell'art. 3.2 per espressa deroga della disposizione transitoria unica. La decisione usa insieme modalità/data di domanda, percorso, fatto causante e versione del pack; applicare `valid_from` alla sola data candidata non basta. Domanda ipotetica restituisce soltanto scenario potenziale, mai data acquisita; domanda reale non è inferita da una data prevista.

#### Requisiti nazionali LGSS

La tabella regola-per-condizione lega fonte autentica, testo applicabile, validità, input/prova, unità e output ternario: LGSS art. 165.1 (alta/assimilada salvo eccezione espressa), art. 205.1(a) + DT 7 (età ordinaria e periodo richiesto), art. 205.1(b) (15 anni e almeno 2 negli ultimi 15 prima del fatto causante) e art. 205.1, secondo comma (se alta/assimilada senza obbligo, i 2 anni entro 15 prima della cessazione dell'obbligo). Il computo dell'età/anzianità usa anni e mesi completi: le frazioni non si equiparano a unità complete. LGSS art. 205.3 consente l'accesso da non alta se requisiti di età e contribuzione sono soddisfatti; se si valuta diritto in Régimen General e in altri regimi spagnoli, richiede inoltre sovrapposizione di almeno 15 anni delle contribuzioni accreditate in ciascuno. Senza il perimetro probatorio inter-regimi, quel ramo è `not_assessed`, non assunto soddisfatto. Status generale, obbligo alla data e data di cessazione restano attributi distinti.

Per la soglia anagrafica, la matrice temporale rinvia alla DT 7 vigente per il giorno e non hard-coda una soglia uniforme: regressioni di contratto includono i valori 2026 (66 anni e 10 mesi, oppure 65 con 38 anni e 3 mesi) e dal 2027 (67, oppure 65 con 38 anni e 6 mesi), e verifica che anni/mesi incompleti non soddisfino la soglia. Anni futuri non coperti dalla fonte/pack sono `not_assessed`.

#### Overlay UE per acquisizione del diritto (non importi)

Input solo da periodi comunicati/riconosciuti dalla legislazione competente: tipo ex art. 1(t) Reg. 883/2004, Stato e schema, intervallo preciso o granularità originale, unità, natura obbligatoria/volontaria/assimilata, regime e attività, prova, eventuale overlap e regime basato su 5/6/7 giorni. Prima si valuta il diritto autonomo nazionale; solo nella misura necessaria si valuta la totalizzazione ex artt. 6 e 50, mantenendo separati i rami nazionale e aggregato. Art. 51(1)-(2): requisiti di attività/occupazione in regime speciale si soddisfano con regime equivalente o, in mancanza, stessa occupazione/attività; se non basta per il regime speciale, verifica l'eventuale computo nel generale solo nei casi previsti e se la persona vi è stata iscritta; periodi di un regime speciale possono contare nel regime generale di altro Stato alle condizioni del par. 2. Art. 51(3): requisito nazionale di assicurazione al materializzarsi del rischio va valutato con la regola UE e l'Allegato XI applicabile, non inferito da un generico status UE. Non si desume la qualità assicurativa dal solo nome del periodo e non si calcola l'importo/pro-rata ex art. 52.

Risoluzione: Reg. 987/2009 art. 12(1)-(2) governa richiesta/conferma istituzionale e somma nella misura necessaria solo di periodi non sovrapposti; art. 12(3) dà precedenza al compulsory su voluntary/continued optional coincidente; art. 12(4) al periodo non assimilato su quello assimilato coincidente; art. 12(5) assegna periodi assimilati coincidenti fra Stati secondo l'ultima soggezione obbligatoria prima del periodo, o la prima successiva se non ve n'è una precedente; art. 12(6), se il tempo esatto non è determinabile, presume assenza di overlap e consente il computo quando favorevole e ragionevolmente praticabile, con evidenza separata della presunzione. Ogni altra sovrapposizione decisiva non classificata resta gap. Conversione solo quando necessaria e a partire dall'unità comunicata dall'istituzione ex art. 13(1)(a): applicare la tabella legale 5/6/7 giorni, conversioni per unità/frazioni e arrotondamento dell'art. 13(1)(b)-(e); imporre i massimi annuali dell'art. 13(2), la modalità unica vs anno per anno secondo comunicazione (13(3)) e la dichiarazione 5/6/7 (13(4)). Conservare input nativo, passaggi e output convertito; input non comunicato/ambiguo che cambia la conclusione => gap. Il controllo d'acquisizione non restituisce importo teorico/effettivo né pro-rata.

#### Ricerca, materialità e output

`search_lower_bound` è valido solo se una prova di completezza della storia (contributi nazionali, periodi UE potenzialmente rilevanti e copertura delle versioni normative) copre tutto l'intervallo precedente; altrimenti è `null` e nessun output può chiamarsi “primo”. Per ogni giorno e per ciascun percorso d'art. 3 compatibile, la condizione produce `true`, `false` o `unknown`. Contratto malformato/schema o enum incompatibile => `invalid_contract`; in record strutturalmente valido, prova/fonte assente => `unknown` + gap. Un giorno è scartabile solo se un falso verificato esclude tutti i percorsi pertinenti; un candidato anteriore con un ramo materialmente ignoto interrompe la scansione con `not_assessed`, `candidate_date=null`, `data_gaps`, e nessun giorno successivo è promosso. Primo giorno per cui tutti i requisiti di almeno un path in-scope sono provati => `potentially_eligible`, con path e lineage; non è accertamento legale né riconoscimento. Ogni risposta porta `human_review_required: true` non disattivabile e dichiara che è un supporto informativo non conclusivo.

#### Test contrattuali richiesti

Golden positivi/negativi per art. 3.1, 3.2(a-e), conflitti e art. 3.3 fuori scope; finestre di domanda distinte per 3.1, 3.2, 3.3 e domanda internazionale con termine provato/mancante; confine 15/16 giugno 2022 e deroga solo 3.2; status alta con obbligo, alta/assimilada senza obbligo, no-alta e anchor appropriato; art. 205.3 multi-regime con/senza 15 anni sovrapposti; fasce DT 7 2026/2027 e frazioni; diritto nazionale autonomo vs totalizzato, art. 51(1)-(3) equivalente/non equivalente, affiliation and Annex XI; art. 12(3)-(6) mandatory/voluntary, assimilated/non-assimilated, assignment priority and presumption; conversione 5/6/7, frazioni, arrotondamento, cap annuo, conversione totale vs annuale; lower bound completo/incompleto; falso anteriore decisivo, ignoto anteriore decisivo e ignoto non materiale; schema invalido distinto da prova mancante; `human_review_required` obbligatorio.

#### Fonti e limiti

Verifica fonti: 2026-10-16. [RD 453/2022, testo BOE](https://www.boe.es/eli/es/rd/2022/06/14/453/dof/spa/pdf) artt. 2-4, DT unica e DF decima; il consolidato BOE dichiara “sin modificaciones”. [LGSS, testo autentico di pubblicazione](https://boe.es/eli/es/rdlg/2015/10/30/8/dof/spa/pdf) e [consolidato informativo BOE aggiornato 2026-10-03](https://www.boe.es/buscar/act.php?id=BOE-A-2015-11724&p=20261003&tn=0), artt. 165/205 e DT 7; ogni campo normativo deve puntare alla versione temporale pertinente, il consolidato non sostituisce la pubblicazione autentica. [Reg. 883/2004, atto EUR-Lex](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32004R0883) e [consolidato documentale 2019-07-31](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02004R0883-20190731); [Reg. 987/2009, atto EUR-Lex](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32009R0987) e [consolidato documentale 2018-01-01](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02009R0987-20180101). Gli atti in GU/DOUE prevalgono sul consolidato. Nessuna guidance amministrativa sovrascrive la legge.

**Perimetro V4.14r:** solo specifica documentale v3 e review esatta. Fuori scope Knowledge/Rules/Tests/Engine, calcoli individuali, dati personali, AML/CRS/DAC non attivati da questo task, riconoscimento, effetti economici, pagamento, pro-rata/importi e timeline complessiva. Il gate è autorizzato dall'utente il 2026-10-16 per un solo tentativo bounded massimo 5 minuti; il risultato resta vincolato alla v3 e non autorizza runtime.

### Esito review normativa indipendente — 2026-10-16

**NO-GO** per l'esatta `spanish-first-eligibility-contract/v3`, conclusa read-only nel timebox. La struttura normativa è in gran parte corretta; restano quattro gap deterministici:

1. **Volontà e domanda internazionale:** introdurre `applicant_intent` canonico/provato, distinto dal path derivato; per la domanda estera richiedere il riferimento alla norma internazionale e la verifica della sua applicabilità personale, materiale e temporale. Intento/strumento mancante in struttura valida => `unknown/not_assessed + data_gaps`; contraddizione => `invalid_contract`.
2. **Unità contributive:** restringere la regola “anni e mesi completi” all'uso espressamente previsto dall'art. 205.1(a)/DT 7 per la soglia contributiva della fascia di età. La carenza 15 anni e 2/15 dell'art. 205.1(b) ha verifica e unità normative proprie, non ereditate per analogia.
3. **Coordinamento UE:** attribuire la totalizzazione dei periodi all'art. 6; distinguere art. 52(1)(a) (diritto nazionale autonomo) da art. 52(1)(b)-(5) (calcolo importi, fuori scope); trattare art. 50 come liquidazione/differimento/ricalcolo, non come fonte della totalizzazione. Rendere computabile l'intero test art. 51(3): precedente assicurazione nel regime nazionale e copertura dello stesso rischio nell'altro Stato alla data del rischio oppure prestazione dovuta per lo stesso rischio, inclusa la clausola art. 57.
4. **Dominio di ricerca:** definire `search_upper_bound`/`as_of_date`, intervallo finito obbligatorio e risultato distinto `no_candidate_in_complete_range`; usare la truth table per path compatibili: positivo se almeno un path è interamente true; scartabile se ogni path ha almeno un false decisivo; `not_assessed` se non esiste un path provato e almeno un path potrebbe ancora risultare true. Un unknown su un altro path non blocca quando un path è già provato.

Fonti e limiti verificati sono quelli elencati nella v3: atti autentici BOE/DOUE distinti dai consolidati informativi. La review conferma i rami RD 453/2022 3.1, 3.2(a-e), 3.3 e il transitorio; LGSS 165/205/DT 7, i calcoli 15/2 e art. 205.3; Reg. 987/2009 artt. 12(1)-(6) e 13(1)-(4), inclusa la presunzione 12(6). Il NO-GO non approva alcun rule pack, Knowledge/Rules/Tests/Engine, calcolo, data personale, riconoscimento, effetto economico, pagamento, pro-rata o timeline IT/ES/UE.

V4.14r si chiude solo come audit documentale NO-GO. Il prossimo candidato V4.14s dovrà produrre la v4 correggendo esattamente questi quattro gap e ottenere una nuova autorizzazione per la review; il gate v3 non si trasferisce.

### Prossimo incremento candidato — V4.14s

Preparare `spanish-first-eligibility-contract/v4` con: prova canonica della volontà e base internazionale della domanda estera; regole di complete-year/month circoscritte al requisito di età e carenze 15/2 versionate separatamente; separazione corretta fra aggregazione art. 6, prestazione autonoma art. 52(1)(a), art. 50 e calcolo art. 52(1)(b)-(5), con predicati art. 51(3); intervallo finito e truth table ternaria per ogni percorso. Una nuova review normativa richiede esplicita autorizzazione utente; nessun GO o budget di V4.14r si trasferisce.

---

## Incremento completato precedente — V4.14q — Spanish date-level eligibility contract remediation and review

**Stato:** `done` — NO-GO normativo limitato alla specifica documentale v2; nessun GO runtime
**Tipo:** `audit`
**Versione sottoposta al gate:** `spanish-first-eligibility-contract/v2`

### Contratto v2 proposto

La capability futura cerca il primo **giorno** supportato di possibile acquisizione del diritto alla pensione contributiva ordinaria spagnola nel solo Regimen General. Il mese è una proiezione descrittiva del giorno, non l'unità di valutazione. Non si valuta convenzionalmente l'ultimo giorno del mese. Il risultato è un candidato potenziale e non un diritto riconosciuto, una decorrenza economica o una data di pagamento.

Ogni valutazione giornaliera riceve separatamente: `candidate_date`; `hecho_causante_date`; `application_date_or_hypothesis`; `article_3_path` (caso concreto RD 453/2022 art. 3, incluso il relativo par. 2 quando applicabile); status al fatto causante; esistenza dell'obbligo contributivo in quella data; `contribution_obligation_cessation_date`; periodi contributivi con unità, intervalli, regime, fonte e provenienza. Data e ipotesi di domanda possono identificare un percorso potenziale, ma non provano domanda presentata, fatto acquisito o riconoscimento.

La verifica normativa separa requisiti anagrafici e contributivi LGSS, status, carenza generale e carenza specifica. Lo status sintetico `alta/assimilada/no_alta` non sostituisce il percorso normativo né gli input distinti sull'obbligo e sulla sua cessazione. I periodi devono essere localizzati temporalmente: unità o conversioni non provate, sovrapposizioni non risolte e date assenti sono gap, salvo una presunzione normativa esplicitamente applicabile e documentata.

Il rule pack corrente può supportare solo date da `valid_from=2022-06-16`, efficacia RD 453/2022; date precedenti richiedono un pack storico esplicito e non possono ereditare le regole correnti. Il contratto UE copre l'acquisizione del diritto secondo Reg. 883/2004 artt. 1(t), 6, 50-52 e 51 e Reg. 987/2009 artt. 12-13: distinguere diritto autonomo nazionale da totalizzazione potenziale e periodi computabili, senza calcolare pro-rata o importi. Prevale l'atto primario BOE/EUR-Lex applicabile; la guidance Seguridad Social è solo interpretativa e subordinata.

La ricerca richiede `search_lower_bound` source-bound e motivato. Per ciascun giorno in ordine cronologico si valuta se esiste almeno un percorso potenzialmente qualificante. Se un giorno precedente è potenzialmente qualificante ma non valutabile per storia incompleta, regola fuori copertura, status/obbligo ignoti o periodi decisivi non risolti, il risultato è `null` con `data_gaps`: non si salta al giorno seguente. Il lower bound non dimostrato completo non autorizza a presentare un giorno successivo come primo.

**Test contrattuali richiesti prima di un eventuale slice eseguibile:** soglie anagrafiche 2026/2027 e confini di anno; giorno di compleanno e fatto causante nello stesso mese; febbraio/leap day e fine mese; domanda nei limiti temporali dell'art. 3 e ciascun caso pertinente del par. 2; alta con/senza obbligo, assimilada e non alta con anchor di cessazione; soglie 15 anni e 2/15 su finestre ancorate alla data; periodi UE autonomi/totalizzati, unità, overlap e periodi non datati; un giorno anteriore non valutabile; date anteriori al 2022-06-16, fonti stale e validità/provenance.

**Perimetro V4.14q:** solo specifica documentale e review dell'esatto testo v2. Fuori scope: modifiche a Knowledge/Rules/Tests/Engine, calcoli individuali, riconoscimento, decorrenza, pagamento, pro-rata/importi e prima data complessiva IT/ES/UE. Un GO autorizza solo la specifica documentale v2, non runtime.

**Autorizzazione review:** l'utente ha ri-autorizzato il 2026-10-16 un solo tentativo indipendente, con timebox complessivo massimo di cinque minuti. Timeout significa esito non ricevuto, non GO/NO-GO; nessun retry ulteriore senza nuova autorizzazione.

### Esito review normativa indipendente — 2026-10-16

**NO-GO** per l'esatta specifica `spanish-first-eligibility-contract/v2`; review read-only conclusa nel timebox, senza dati personali o modifiche. La direzione day-level e fail-closed è confermata, ma per rendere il contratto implementabile restano sei blocchi: (1) matrice/enum e derivazione del fatto causante per RD 453/2022 art. 3.1, 3.2(a-e), 3.3 e finestre di domanda distinte; (2) regole temporali della disposizione finale decima e transitoria unica, inclusi i casi 3.2 e la distinzione fra domanda reale/ipotetica; (3) requisiti LGSS source-bound artt. 165.1, 205.1(a-b), 205.3 e DT 7, con anchor corretti, carenza 15 anni e 2/15, periodi completi e versionamento; (4) computo UE verificabile: periodo ex 1(t), totalizzazione necessaria ex art. 6, diritti autonomi/aggregati, art. 51, overlap ex 987/2009 art. 12 e conversioni art. 13; (5) schema testabile per lower bound, materialità, esiti ternari e differenza fra contratto invalido e prova mancante; (6) output con `human_review_required: true` obbligatorio e non conclusivo.

Fonti primarie indicate dal reviewer: [RD 453/2022, BOE testo autentico](https://www.boe.es/eli/es/rd/2022/06/14/453/dof/spa/pdf) e [pubblicazione BOE con disposizioni transitoria/finale](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-9850&lang=es); [LGSS, testo autentico originario](https://boe.es/eli/es/rdlg/2015/10/30/8/dof/spa/pdf) e [consolidato informativo BOE](https://www.boe.es/buscar/act.php?id=BOE-A-2015-11724); [Reg. 883/2004 atto](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32004R0883) e consolidato 2019-07-31; [Reg. 987/2009 atto](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32009R0987) e consolidato 2018-01-01. Il consolidato resta documentale; prevalgono gli atti autentici pubblicati in GU/DOUE.

V4.14q chiude solo il ciclo documentale NO-GO; V4.14 resta `blocked`. Il successivo candidato V4.14r dovrà risolvere questi sei blocchi in una v3 documentale e ottenere una nuova autorizzazione esplicita prima del gate normativo. Nessuna modifica a Knowledge/Rules/Tests/Engine, calcolo, riconoscimento, decorrenza, pagamento, pro-rata o timeline complessiva.

---

## Incremento completato precedente — V4.14p — Spanish national first-eligibility-month contract audit

**Stato:** `done` — GO limitato alla definibilità documentale; NO-GO alla bozza come contratto implementabile
**Tipo:** `audit`

### Piano

Definire, prima di qualsiasi regola eseguibile, il contratto source-bound per la ricerca del primo mese in cui potrebbe essere acquisito il diritto alla pensione contributiva ordinaria spagnola nel solo Regimen General. Il perimetro candidato include: requisiti e scala d'età LGSS artt. 165/205 e DT 7; hecho causante secondo RD 453/2022; carenza generale e specifica secondo lo status al fatto causante e, quando applicabile, anchor dalla cessazione dell'obbligo contributivo; aggregazione UE dei soli periodi rilevanti per acquisire il diritto. Il contratto deve distinguere mese candidato, data del fatto causante e data/condizioni di domanda, e non deve inferire riconoscimento, decorrenza economica o pagamento.

La ricerca proposta scandisce i candidati in ordine cronologico usando solo periodi e status con provenienza/validità verificabili. Per ogni mese serve una valutazione separata delle condizioni nazionali e dell'eventuale totalizzazione UE. Primo candidato non valutabile, storia incompleta, status o anchor ignoto, regola non coperta o totalizzazione irrisolta interrompono la scansione con `null` e `data_gaps`: non si salta a un mese successivo. Output candidato: primo mese di eligibility supportato, non data pensionistica complessiva.

### Perimetro e stop

Solo audit del contratto per pensione ordinaria contributiva nel Regimen General e fonti ufficiali spagnole/UE. Fuori scope: altri regimi, anticipata/parziale/flessibile, pro-rata/importi, riconoscimento, decorrenza, pagamento, regole eseguibili e dati personali. Nessuna modifica a Knowledge/Rules/Tests/Engine prima dell'esito indipendente. V4.14 resta `blocked` finché i percorsi nazionali e l'overlay UE non sono valutati.

### Fonti e verifica

Fonti: BOE LGSS (consolidato aggiornato 2026-10-03), RD 453/2022 artt. 3-4, Seguridad Social ufficiale e EUR-Lex Reg. 883/2004/987/2009. La data consolidata non sostituisce il controllo degli atti ufficiali e delle date di efficacia. Review normativa indipendente conclusa con GO limitato alla definibilità e NO-GO alla bozza come implementabile. Suite completa Engine: 762 test, 0 failure, 0 errori, 0 skipped; roadmap audit, execution guardrails e diff-check passano. Nessuna modifica a Knowledge/Rules/Tests/Engine e nessun dato personale.

### Esito review normativa indipendente — 2026-10-16

Il reviewer concede **GO limitato alla definibilità documentale** e **NO-GO alla bozza corrente come contratto implementabile**. La LGSS consolidata BOE è aggiornata al 2026-10-03; RD 453/2022 è efficace dal 2022-06-16; EUR-Lex riporta i consolidati 883/2004 al 2019-07-31 e 987/2009 al 2018-01-01. Il consolidato resta informativo e va legato agli atti autentici.

Finding da risolvere in una nuova versione: (1) cercare per giorno e proiettare il mese, mai valutare convenzionalmente a fine mese; (2) distinguere data candidata, fatto causante, data/ipotesi di domanda e percorso ex art. 3 RD 453/2022; (3) acquisire separatamente status al fatto causante, obbligo contributivo in quella data e data di cessazione dell'obbligo; (4) limitare il pack corrente a `valid_from=2022-06-16` o aggiungere copertura storica; (5) includere Reg. 883/2004 artt. 1(t), 6, 50-52 e 51 e Reg. 987/2009 artt. 12-13 nel contratto UE; (6) formalizzare lower bound/materialità della scansione e trattare unità, overlap o periodi UE senza collocazione temporale come gap; (7) non elevare la guidance Seguridad Social sopra RD 453.

Nessun GO a modifiche Knowledge/Rules/Tests/Engine, pro-rata/importi, date individuali, riconoscimento, decorrenza, pagamento o prima data complessiva. Il successivo incremento candidato V4.14q dovrà presentare una specifica giornaliera v2 per review indipendente; il GO di V4.14p non si trasferisce a quella versione.

### Prossimo incremento candidato — V4.14q

Correggere la specifica date-level in documentazione/roadmap, legare le fonti e fissare gli input per i casi ex art. 3 RD 453, quindi richiedere un nuovo gate normativo sulla versione esatta prima di Knowledge/Rules/Tests/Engine. Questo è un nuovo ciclo: richiede autorizzazione esplicita; nessun dato personale.

## Incremento completato precedente — V4.14o — Audit di vigenza delle fonti UE per il contratto Art.57

**Stato:** `done` — GO normativo limitato all'aggiornamento documentale delle fonti UE
**Tipo:** `audit`

### Piano

Confrontare, alla data 2026-10-16, le disposizioni UE effettivamente invocate dal contratto V4.14n e dalle note IT/ES con gli atti autentici e le modifiche ufficiali pertinenti: Reg. 883/2004 artt. 50-57 e Allegato VIII parti 1/2; Reg. 987/2009 artt. 12-13, 43, 46-47 e 93-94. Registrare per ciascun riferimento l'atto, la modifica/rectifica, l'efficacia e l'ambito territoriale, distinguendo testo autentico da consolidato documentale.

### Perimetro e stop

Solo fonti UE necessarie a verificare il contratto Art.57 e aggiornamenti minimi delle note Knowledge dopo GO indipendente. Fuori scope: casi individuali, timeline o pro-rata eseguibili, rule pack, test funzionali, engine, modifiche normative nazionali non necessarie e dati del workspace. Massimo 2 deleghe. Se la vigenza o l'applicabilità territoriale non è provata, documentare i gap e mantenere V4.14 `blocked`; nessun GO runtime.

### Evidenza iniziale

**Esito del gate:** GO limitato alla nota Knowledge UE dopo confronto con gli atti autentici e review indipendente. Per 883/2004, il consolidato corrente EUR-Lex è 2019-07-31: 2019/1149 modifica l'art. 1 e inserisce l'art. 74a, non gli artt. 50-57; 2017/492 tocca Allegato VIII per voci Polonia/Svezia/Regno Unito, non Italia/Spagna. Per 987/2009, il consolidato corrente è 2018-01-01: 2017/492 modifica solo Allegati 1 e 3, non gli artt. 12-13, 43, 46-47 o 93-94. Sono state registrate le rettifiche 2016 al Reg. 1368/2014 (Allegato 1), 2018 (987/2009 art. 75(1), anche versione ES), 2023 (883/2004 art. 14(2), HR) e 2026 (987/2009, HR/SV), senza impatto sugli articoli richiamati. La proposta COM(2026) 980 è espressamente esclusa dal diritto vigente. Per Italia/Spagna, entrambe UE, il gate non estende l'esito a SEE/Svizzera.

### Verifica prevista

Verifiche finali: review normativa indipendente (GO limitato al documento), suite completa Engine 762 test, 0 failure, 0 errori, 0 skipped; validazione `current-work.schema.json`; `roadmap_audit.py` OK (`current=V4.14b`, `audit_due=false`); `validate-execution-guardrails.py` OK; `git diff --check` OK. Nessuna modifica a Rules, Tests, Engine o calcoli. V4.14n conserva GO limitato alla specifica documentale v0.17; V4.14 resta `blocked` e la timeline non è approvata.

## Ultimo incremento funzionale — V4.14h

**Titolo:** Italian post-1995 20-year contribution plus threshold eligibility path
**Stato:** `done` — GO normativo limitato sul path e suite engine completa verde, 762 test con 0 failure, 0 errori e 0 skip.
**Tipo:** functional

### Obiettivo

Costruire la ricerca deterministica del primo mese supportato per il ramo italiano post-1995 con 20 anni qualificanti e importo pensionistico mensile documentato almeno pari alla soglia dell'assegno sociale applicabile. Il GO normativo pre-implementazione è limitato a questo contratto; il ramo è separato da V4.14g (71 anni/5 anni effettivi) e non produce la prima data complessiva.

### Piano

1. Cercare solo nei mesi osservati coperti dal pack, a partire da 2026-01; definire il risultato come il primo mese in cui tutti i requisiti sono provati alla fine del mese, non come giorno esatto o prima data complessiva.
2. Per ogni mese, richiedere snapshot source-bound del totale cumulativo dei 20 anni qualificanti e prove separate dell’importo pensionistico documentato e della soglia annuale; non convertire unità, calcolare importi o proiettare contributi.
3. Vincolare ogni prova d’importo al mese o a un intervallo di validità che lo includa; mantenere scope source-bound per coorte post-1995, dipendente FPLD nell’AGO, gestione singola e profilo ordinario, con cessazione provata non oltre la fine del mese candidato.
4. Scansionare in ordine cronologico: se età e 20 anni sono provabili in un anno con soglia non supportata (2027–2028 nel pack corrente), fermarsi su quel primo candidato con `not_assessed` + `data_gaps`; non saltarlo per dichiarare eleggibile un mese successivo.
5. Rifiutare storia incompleta, fonti stale/fuori copertura, unità ambigue e profili esclusi; mantenere `human_review_required` e testare confini 2026–2028, amount evidence mensile, soglie esatte, gap annuali e storia incompleta.

**Fuori scope:** prima data complessiva, ramo 71/5 già chiuso in V4.14g, profili speciali, altre gestioni, ES/UE, importi calcolati, riconoscimento, decorrenza, pagamento, contribuzione futura, workspace.
**Stop condition:** il risultato è denominato esclusivamente “primo mese di eligibility — percorso post-1995 20 anni + soglia”; ogni gap resta esplicito e V4.14 rimane `blocked`.

### Gate normativo enabling slice — 2026-10-14

**Esito:** GO limitato sull’enabling slice. Il pack e il consumer vincolano il 2026 a 546,24 EUR/13 mensilità, separano le provenance e bloccano 2027–2028 come gap; lo scope è FPLD dipendente nell’AGO. Allora restavano fuori scope la ricerca mensile completa, la prima data complessiva e ogni timeline, importo calcolato, riconoscimento, decorrenza o pagamento.

### Gate normativo pre-implementazione ricerca mensile — 2026-10-14

**Esito:** GO limitato dopo revisione del contratto. NO-GO iniziale risolto precisando valutazione a fine mese, prove mensili source-bound separate per contribuzione e importo, validità dell'importo sul mese candidato, scansione cronologica con stop al primo candidato la cui soglia annuale non è supportata e fail-closed su storia/scope/freshness. Autorizza solo il consumer descritto sopra; non sblocca V4.14.

### Verifica implementazione e gate di chiusura — 2026-10-14

Il consumer `search_first_post_1996_ordinary_threshold_eligibility_month` e il modulo eligibility passano 26/26 test; il GO normativo post-implementazione è limitato a questo path e non rileva regressioni sul ramo 71/5. Il gruppo regressioni della remediation passa 156/156 test. La suite completa dell'engine passa 762/762 test, con 0 failure, 0 errori e 0 skip. V4.14h è chiusa; V4.14 resta `blocked` per i gate di timeline separati.

### Rettifica verifica suite — 2026-10-14

La remediation ha corretto il conteggio/catalogo del corpus citabile, aggiornato fixture sintetiche ES/UE per dichiarare lo status assicurativo richiesto e rispettare la validità 2026 del pack, allineato le aspettative al gate freshness condiviso, sostituito il test POSIX con una verifica platform-aware e il link privilegiato con una junction Windows rilevata dal consumer, e reso stabile il test di autenticazione API senza body anticipato. La review normativa indipendente ha dato GO limitato alle sole correzioni di fixture/aspettative: nessuna regola, soglia o formula è cambiata. V4.14 resta `blocked` finché non è definita e verificata la timeline IT/ES/UE e la distinzione fra eligibility, riconoscimento, decorrenza e primo pagamento.

### Incremento documentale chiuso — V4.14i

Roadmap audit eseguito il 2026-10-15: OK (`current=V4.14b`, `functional_since_audit=2`, `audit_due=false`). V4.14a non è selezionabile perché dipende dalla timeline V4.14, ancora `blocked` dal NO-GO sul contratto completo. V4.14i è `completed` come audit documentale: dopo i due NO-GO corretti, il reviewer indipendente ha emesso GO limitato sulle precisazioni di art. 57(2)-(3), raccordo con art. 52 e transitorio art. 94(1); suite completa engine 762/762, 0 failure, 0 errori, 0 skip. Caveat per un futuro uso eseguibile: esplicitare art. 52(4)(i)-(ii), incluse condizioni anti-cumulo artt. 54-55 ed eccezione art. 55(2). Nessuna modifica a Rules/Engine e nessun calcolo di date; il GO non approva timeline né V4.14, che resta `blocked`. Oggi il motore può cercare un mese di eligibility soltanto nei due rami italiani path-specific approvati; non calcola la prima data complessiva IT/ES/UE né riconoscimento, decorrenza economica o primo pagamento. Prossimo passo: ricalcolare con roadmap-index; V4.14a resta non selezionabile.

### Incremento documentale chiuso — V4.14j — Art. 52(4)(i)-(ii)

**Stato:** `done` — GO normativo limitato, solo Knowledge/documentazione.

Il caveat segnalato dal reviewer di V4.14i è stato verificato sul testo ufficiale/consolidato EUR-Lex e integrato nella nota Knowledge: art. 52(4) richiede condizioni cumulative (caso in Allegato VIII parte 1; regole anti-cumulo artt. 54-55 assenti o eccezione art. 55(2) applicabile; art. 57 non applicabile nel caso concreto). La nota distingue inoltre parte 1 e parte 2 dell'Allegato VIII e registra che la versione consolidata 2019 non elenca voci IT/ES in parte 1, con riserva sugli schemi specifici e atti successivi. Review normativa indipendente: GO limitato al diff documentale.

**Verifica:** suite completa engine 762/762 con 0 failure, 0 errori e 0 skip; roadmap audit, guardrail e schema planner da confermare al gate di chiusura. **Fuori scope:** rule pack, test eseguibili, Engine, importi/pro-rata, date individuali, timeline IT/ES/UE e accesso a `family-office-workspace/`. V4.14 resta `blocked`; nessun calcolo complessivo è approvato. Prossimo passo: V4.14k, riesame normativo indipendente del contratto per il primo mese complessivo IT/ES/UE; nessuna implementazione o data individuale prima di un GO esplicito.

### Incremento abilitante completato — V4.14k — First overall pension month contract reassessment

**Stato:** `done` — NO-GO per il primo mese complessivo; GO limitato alla pianificazione di ulteriori slice.
**Tipo:** `audit`

Il reviewer normativo indipendente conclude che l'attuale perimetro non può restituire un primo mese complessivo IT/ES/UE non nullo. Mancano la ricerca mensile nazionale spagnola, la ricerca del percorso italiano pre-1996, la copertura di tutti i percorsi potenzialmente anteriori e un overlay UE che separi diritti autonomi/totalizzati. Il consumer UE accetta un solo `retirement_date`; il consumer spagnolo valuta il mese fornito e non cerca il primo.

Finding immediato di coerenza: la Knowledge descrive l'art. 57 in termini di durata assicurativa giuridicamente riconosciuta e condizioni cumulative, mentre il rule pack/consumer eseguibile usa una soglia fissa di 12 mesi di calendario. Il contract non espone separatamente l'eventuale esonero dall'obbligo di pagamento. Inoltre la matrice timeline contiene una nota storica incoerente sullo stato del pack. Questi rilievi non sono stati corretti in V4.14k e richiedono un gate successivo.

**Decisione:** NO-GO per Rules/Engine, date individuali o prima data complessiva; GO solo per pianificare il contratto fail-closed che combina ricerche nazionali indipendenti e restituisce `null + data_gaps` se un percorso potenzialmente anteriore resta non valutato. Restano distinti eligibility, aggregazione/pro-rata, riconoscimento, decorrenza e pagamento. Review statica; nessun dato personale/workspace consultato.

**Fonti verificate:** EUR-Lex Reg. 883/2004 artt. 50-57 e Reg. 987/2009 artt. 12-13; BOE LGSS consolidato aggiornato al 2026-10-03, artt. 165/205 e DT 7; RD 453/2022, artt. 3-4. Le fonti amministrative INPS sono guidance ufficiale, non fonte legislativa primaria. Le fonti e i periodi specifici restano da legare nei rule pack.

### Gate normativo chiuso — V4.14l — Art. 57 duration and payment-obligation contract audit

**Stato:** `done` — GO limitato alla Knowledge; NO-GO al criterio eseguibile basato su 12 mesi di calendario
**Tipo:** `audit`

Il reviewer conferma che art. 57(1) richiede congiuntamente durata giuridica strettamente inferiore a un anno e assenza di diritto autonomo considerando soltanto i periodi dello Stato/schema; Reg. 987/2009 artt. 12-13 impone periodi comunicati, classificazione delle sovrapposizioni, unità originaria e conversioni specifiche. I parr. 2-3 riguardano importo teorico e attribuzione dell'obbligo di pagamento, distinti dall'eligibility nazionale e dal pro-rata. La soglia eseguibile `spain_months < 12` è NO-GO: la Knowledge non può giustificare un conteggio di mesi di calendario senza schema e conversione provati.

### Gate pre-implementazione chiuso — V4.14m — Art. 57 source-bound duration contract

**Stato:** `done` — NO-GO limitato sul contratto proposto
**Tipo:** `audit`

Il reviewer conferma che la struttura di base è corretta, ma non ancora sufficiente per autorizzare Rules/Tests/Engine. Richiede un contratto corretto e una nuova review pre-implementazione. Finding essenziali: aggiungere benefit/legislazione/versione/data di materializzazione del rischio e rilevanza di ogni periodo per quella prestazione; distinguere le conversioni art. 13 per scopo ex art. 6, art. 52 o non applicabile, includendo granularità, conversione aggregata/annuale, frazioni/arrotondamenti e massimi annuali; classificare tutti i casi art. 12, inclusa la presunzione del par. 6 e usare art. 43(1) Reg. 987/2009 per teorico/effettivo; source-bind diritto autonomo alla regola nazionale, validità, data di rischio e prove; orchestrare art. 57(3) per tutte le istituzioni; usare short-circuit ternario e `not_applicable` per i campi condizionali.

### Incremento completato — V4.14n — Complete Art. 57 contract specification

**Stato:** `done` — GO normativo limitato alla specifica documentale v0.17, nessun runtime
**Tipo:** `audit`

Redigere la specifica completa recependo i finding V4.14m: oggetto normativo legato a Stato, prestazione, schema, legislazione/versione, data di materializzazione del rischio e data di valutazione; periodi comunicati classificati e rilevanti per il beneficio; art. 12 con categorie/enumerazioni e par. 6 per date imprecise; art. 13 solo quando e per lo scopo di conversione pertinente, distinguendo comunicazione aggregata/annuale, unità sorgente/destinazione, direzione, frazioni/arrotondamenti e massimo annuale; art. 43(1) per teorico ed effettivo; verifica autonoma nazionale source-bound; Allegato VIII parte 2; orchestrazione multi-istituzione per art. 57(3); status ternari separati e short-circuit con gap solo sui campi decisivi non valutati.

Il risultato resta fail-closed senza trasformare ogni `null` in gap: campi condizionali non pertinenti assumono `not_applicable`; condizioni false decisive short-circuitano; dati decisivi mancanti producono `article_57_not_assessed + data_gaps`. Il reviewer indipendente ha dato GO limitato all'esatta specifica documentale v0.17 dopo aver ricalcolato i vettori v4 e verificato il golden duration-mode razionale e il gate umano. Il GO non autorizza modifiche Knowledge/Rules/Tests/Engine, calcoli o decisioni; V4.14 resta `blocked`.

#### Contratto v0.17 — numeri esatti e revisione umana obbligatoria, GO documentale limitato

Il record è una valutazione di uno specifico beneficio, schema, normativa e data di rischio, non un totale generico degli anni contributivi.

| Campo | Forma/valori | Vincolo |
|---|---|---|
| `contract_schema_version` | `v0.17` | Obbligatorio solo al root; missing/unknown/incompatible invalida strutturalmente il contratto; vietato nei nested |
| `canonicalization_profile` | `fo-art57-c14n-v4` | Obbligatorio al root, segment e treatment; deve coincidere esattamente ai tre livelli; missing/unknown/mismatch invalida strutturalmente il contratto |
| `human_review_required` | `true` | Obbligatorio e non disattivabile al root; conclusioni su Art. 57, obbligo o pagatore restano preliminari e non sono decisioni legali definitive |
| `member_state`, `benefit_id`, `benefit_type` | ID di giurisdizione e beneficio | Necessari per isolare il beneficio esaminato |
| `scheme_id`, `competent_institution` | ID versionati | Devono identificare lo schema nazionale e l'istituzione che comunica/applica i periodi |
| `applicable_legislation_id`, `applicable_legislation_version` | ID/versione + `valid_from`/`valid_to` | Devono coprire `risk_materialization_date` |
| `risk_materialization_date`, `assessment_date` | date ISO | La prima fissa il momento rilevante per le condizioni; la seconda documenta quando è stata valutata la regola |
| `transitional_applicability` | record source-bound per Stato e data di applicazione | Dichiara regola di transizione applicabile, date territoriali, disposizione, fatto trigger, stato ternario ed evidenze; l'ignoto decisivo blocca la valutazione |
| `periods[]` | periodi comunicati per Stato/schema | Conservare valore/unità originari, inizio/fine o precisione disponibile e `evidence_refs` |
| `period_kind` | `insurance`, `employment`, `self_employment`, `residence` | Tipo del periodo; è un asse distinto dalla natura assicurativa |
| `insurance_nature` | `compulsory`, `voluntary`, `continued_optional`, `equivalent`, `not_applicable` | Natura attestata/classificata con fonte; non inferirla dal solo intervallo temporale |
| `qualifies_for_or_directly_increases_benefit` | `true`, `false`, `null` | Determinato per il beneficio specifico secondo la legislazione sotto cui il periodo è maturato |
| `article_12_treatments[]` | record `{schema_version, canonicalization_profile, segment_id, treatment_id, rule, participant_period_refs[], competing_period_refs[], resolution, assignment_target, evidence_refs[]}` | `schema_version` e `canonicalization_profile` sono obbligatori e root-matched; `contract_schema_version` non è ammesso nei nested; trattamento legato a un solo segmento; `participant_period_refs[]` identifica tutti e soli i periodi le cui disposition lo referenziano; ID canonico univoco; per art. 12(5) `assignment_target` è obbligatorio e fonte-proveniente |
| `aggregation_needed_under_article_6` | `true`, `false`, `null` + `aggregation_purpose` | Per art. 12(2), indica se l'aggregazione è necessaria e per quale scopo ex art. 6; non aggiunge periodi indiscriminatamente |

Per v0.17 la codifica razionale è parte dello schema dei valori, non cambia la serializzazione JSON: oggetti `{numerator, denominator}` canonici con chiavi ASCII ordinate, interi decimali e nessun float. In tutte le grammatiche sottostanti, ogni placeholder `number` e ogni misura/risultato quantitativo usa questo oggetto razionale (anche quando è intero); fanno eccezione solo contatori/indici dichiarati esplicitamente interi. Il paragrafo di serializzazione e gli esempi v0.16 sottostanti descrivono la versione precedente; in questa candidata si applicano `contract_schema_version: v0.17` e `schema_version: v0.17` nei nested. `human_review_required` deve restare `true` in ogni output decisionale; mancante, `false` o sovrascritto rende invalido il contratto e nessun consumer può convertirlo in decisione definitiva.

Vettore v0.17 interval: mantenendo i campi del golden storico sottostante, ma impostando `canonicalization_profile: fo-art57-c14n-v4` e `schema_version: v0.17`, il preimage produce `segment_id=sha256:6d8f0bd5b7cce6a2c3e6e00aa88618f3de7a964b866fcb0ea7ee587021eb5b83`; con il medesimo treatment aggiornato al profilo/versione e al nuovo segment ID, `treatment_id=sha256:65e1749c07c5dd6f4fe34bad3b8cb06600c8440664c8e93cc8333efccca02355`. Il serializer base resta `015abd7f5cc57a2dd94b7590f04ad8084273905ee33ec5cebeae62276a97f862`.

Golden duration-mode v0.17, vettore sintetico non normativo: il preimage canonico `{"canonicalization_profile":"fo-art57-c14n-v4","parent_period_refs":["period-r"],"schema_version":"v0.17","source_bounds":[{"native_duration":{"precision":"exact","unit":"day","value":{"denominator":2,"numerator":3}},"native_end":null,"native_start":null,"period_ref":"period-r"}]}` contiene esattamente 3/2 giorni e produce `segment_id=sha256:de46b19ee6ba979c92f5bd3daa54d3c07f981df22db3e923176566574d5db604`. Il test deve ricostruire questi byte, rifiutare il corrispondente float `1.5`, la forma non ridotta `6/4`, denominatore non positivo e campi extra; valori razionali già normalizzati equivalenti hanno una sola rappresentazione e un solo hash canonico.

Art. 12(6) non equivale a “overlap ignoto = gap”: se non è possibile determinare precisamente quando il periodo è maturato, la presunzione di non sovrapposizione opera solo se è favorevole all'interessato e ragionevolmente applicabile. Vanno conservati i fatti che provano entrambe le condizioni; altrimenti il trattamento resta non valutato. Per equivalenze concorrenti, art. 12(5) assegna il periodo all'istituzione dello Stato cui la persona era soggetta obbligatoriamente per ultima prima del periodo, oppure alla prima successiva se prima non vi era assoggettamento obbligatorio.

Matrice operativa obbligatoria per `article_12_treatments[]` (i riferimenti sono a periodi/stati concreti; ogni risoluzione deve registrare regola, concorrenti, esito e prove):

| Regola | Condizione | Trattamento deterministico |
|---|---|---|
| `article_12_2_aggregation` | Periodi di assicurazione, lavoro subordinato, lavoro autonomo o residenza in Stati diversi | Aggregare ai fini dell'art. 6 soltanto quanto necessario e solo se i periodi non si sovrappongono. |
| `article_12_3_compulsory_over_voluntary` | Periodo di assicurazione/residenza obbligatoria coincide con periodo volontario o volontario continuato secondo la legislazione di un altro Stato | Considerare soltanto il periodo obbligatorio. |
| `article_12_4_non_equivalent_over_equivalent` | Periodo di assicurazione/residenza non equivalente coincide con periodo equivalente di un altro Stato | Considerare soltanto il periodo non equivalente. |
| `article_12_5_equivalent_assignment` | Periodo equivalente concorrente attribuibile a uno Stato | Assegnare all'istituzione dello Stato di ultima assicurazione obbligatoria prima del periodo; se assente, a quella del primo assoggettamento obbligatorio successivo. |
| `article_12_6_imprecise_timing_presumption` | Il momento di completamento di periodi di assicurazione/residenza non è determinabile precisamente | Presumere non sovrapposizione con periodi di assicurazione/residenza di altri Stati e tenerne conto solo se vantaggioso e ragionevolmente possibile. |

Il record espone solo al root `contract_schema_version: "v0.16"` e `canonicalization_profile: "fo-art57-c14n-v3"`; il root non usa `schema_version`. Ogni segmento e trattamento espone localmente `canonicalization_profile` e `schema_version`, entrambi obbligatori e identici ai valori del root (`schema_version == contract_schema_version` e `canonicalization_profile` uguale al root); i nested non possono contenere `contract_schema_version`. Non è ammessa inheritance: campi mancanti, profilo/schema sconosciuto o non compatibile, o qualunque mismatch root/segment/treatment invalidano strutturalmente il contratto. I preimage JSON hanno chiavi fisse e nessun campo aggiuntivo: `segment_id` usa `{canonicalization_profile, parent_period_refs, schema_version, source_bounds[]}`; `treatment_id` usa `{assignment_target, canonicalization_profile, competing_period_refs, evidence_refs, participant_period_refs, resolution, rule, schema_version, segment_id}`. Gli array di ID sono unici e ordinati per byte UTF-8. Le chiavi sono i nomi ASCII del contratto e ordinate lessicograficamente per byte UTF-8; collisioni dopo normalizzazione NFC sono invalide. La serializzazione canonica scrive i caratteri Unicode NFC direttamente in UTF-8 (senza BOM), senza whitespace; `/` resta letterale; `"` e `\` sono escaped; ogni carattere U+0000–U+001F è escaped esclusivamente come `\\u00xx` con cifre esadecimali minuscole. Null obbligatori espliciti, campi opzionali assenti omessi; interi decimali senza zeri iniziali, floating point vietato. SHA-256 dei byte UTF-8 restituisce `sha256:` + 64 cifre esadecimali minuscole. Gli ID sorgente sono immutabili. `source_bounds[]` contiene sempre le stesse chiavi `period_ref`, `native_start`, `native_end`, `native_duration`; ciascun campo temporale è oggetto tipizzato o null. Modalità `interval`: start ed end sono entrambi non-null e duration è null; modalità `duration`: start/end null e duration non-null; modalità `unresolved`: start/end null e duration ha `value:null`, `precision:unknown`, `data_gaps` non vuoto. Nessuna chiave è omessa. Per il preimage segmento, `source_bounds[]` deve corrispondere biunivocamente a `parent_period_refs[]`: `period_ref` unici, stessi riferimenti senza mancanti/eccedenti, e ordinamento crescente dei record per `period_ref` in byte UTF-8; una violazione invalida il segmento. Ogni `competing_period_ref` e `participant_period_ref` deve appartenere a `parent_period_refs[]` e avere una disposition nel segmento; `participant_period_refs[]` è il set ordinato di tutti e soli i periodi la cui disposition referenzia quel `treatment_id`. Il set deve coincidere esattamente con l'insieme dei `period_ref` delle disposition che lo referenziano; competitor è un sottoinsieme dei participant. Riferimenti esterni o senza disposition invalidano strutturalmente il trattamento. `segment_id` si calcola su tutti i periodi parent e sui rispettivi bound ordinati secondo tale regola. `treatment_id` include `assignment_target:null` per regole diverse da art. 12(5), mentre per art. 12(5) include l'ID di istituzione selezionato; `assignment_target` è anche presente come dato di input/evidenza nel trattamento e l'output `assigned_institution_ref` è derivato esclusivamente dal singolo trattamento art. 12(5) referenziato e validato. L'ordinamento serializza gli output e non crea priorità legali.

Vettore golden segmento (due parent, modalità interval per entrambi): bytes UTF-8 del preimage `{"canonicalization_profile":"fo-art57-c14n-v3","parent_period_refs":["period-a","period-v"],"schema_version":"v0.16","source_bounds":[{"native_duration":null,"native_end":{"precision":"day","unit":"date","value":"2026-01-30"},"native_start":{"precision":"day","unit":"date","value":"2026-01-01"},"period_ref":"period-a"},{"native_duration":null,"native_end":{"precision":"day","unit":"date","value":"2026-02-13"},"native_start":{"precision":"day","unit":"date","value":"2026-01-15"},"period_ref":"period-v"}]}` producono `segment_id=sha256:2403435838bbb67faa3036fa4985febd5eb662b24608867b0b726c8168fa2ce1`. Golden test per il serializer base: `{"a":1}` → `sha256:015abd7f5cc57a2dd94b7590f04ad8084273905ee33ec5cebeae62276a97f862`.

Vettore golden trattamento: bytes UTF-8 del preimage `{"assignment_target":null,"canonicalization_profile":"fo-art57-c14n-v3","competing_period_refs":["period-v"],"evidence_refs":["evidence-1"],"participant_period_refs":["period-a","period-v"],"resolution":"include_compulsory_exclude_voluntary","rule":"article_12_3_compulsory_over_voluntary","schema_version":"v0.16","segment_id":"sha256:2403435838bbb67faa3036fa4985febd5eb662b24608867b0b726c8168fa2ce1"}` producono `treatment_id=sha256:0efb22b143e869fa15b47973c869922df9cc47c1e6407e61a39131d2c89a6590`.

Frammento golden integrato degli identificatori e dei riferimenti (gli altri campi di valutazione sono omessi perché non concorrono a questi hash):

```json
{
  "contract_schema_version": "v0.16",
  "canonicalization_profile": "fo-art57-c14n-v3",
  "segment": {
    "segment_id": "sha256:2403435838bbb67faa3036fa4985febd5eb662b24608867b0b726c8168fa2ce1",
    "canonicalization_profile": "fo-art57-c14n-v3",
    "schema_version": "v0.16",
    "parent_period_refs": ["period-a", "period-v"],
    "source_bounds": [
      {"native_duration": null, "native_end": {"precision": "day", "unit": "date", "value": "2026-01-30"}, "native_start": {"precision": "day", "unit": "date", "value": "2026-01-01"}, "period_ref": "period-a"},
      {"native_duration": null, "native_end": {"precision": "day", "unit": "date", "value": "2026-02-13"}, "native_start": {"precision": "day", "unit": "date", "value": "2026-01-15"}, "period_ref": "period-v"}
    ],
    "period_dispositions": [
      {"period_ref": "period-a", "treatment_refs": ["sha256:0efb22b143e869fa15b47973c869922df9cc47c1e6407e61a39131d2c89a6590"]},
      {"period_ref": "period-v", "treatment_refs": ["sha256:0efb22b143e869fa15b47973c869922df9cc47c1e6407e61a39131d2c89a6590"]}
    ]
  },
  "article_12_treatments": [
    {"assignment_target": null, "canonicalization_profile": "fo-art57-c14n-v3", "competing_period_refs": ["period-v"], "evidence_refs": ["evidence-1"], "participant_period_refs": ["period-a", "period-v"], "resolution": "include_compulsory_exclude_voluntary", "rule": "article_12_3_compulsory_over_voluntary", "schema_version": "v0.16", "segment_id": "sha256:2403435838bbb67faa3036fa4985febd5eb662b24608867b0b726c8168fa2ce1", "treatment_id": "sha256:0efb22b143e869fa15b47973c869922df9cc47c1e6407e61a39131d2c89a6590"}
  ]
}
```

Le `resolution` ammesse restano vincolate al `rule`: par. 2 `aggregate_non_overlapping_if_needed`, `not_aggregated_not_needed`, `overlap_source_bound_single_count`, `overlap_not_assessed`; par. 3 `include_compulsory_exclude_voluntary`; par. 4 `include_non_equivalent_exclude_equivalent`; par. 5 `assign_last_prior_compulsory_state`, `assign_first_subsequent_if_no_prior`; par. 6 `presume_non_overlap_and_include`, `not_applied_not_advantageous`, `not_applied_not_reasonably_possible`. Una combinazione rule/resolution incompatibile è invalida; più trattamenti compatibili sono mantenuti tutti, mentre conflitti non risolvibili dalle precedenze espresse restano non valutati.

Il periodo grezzo non riceve un unico esito se contiene porzioni temporalmente diverse. Prima della classificazione produrre `period_coordination_segments[]`; ciascun segmento rappresenta un intervallo/durata nativa in cui il set dei periodi concorrenti e la regola applicabile restano costanti:

```text
period_coordination_segments[]:
  segment_id
  canonicalization_profile
  schema_version
  parent_period_refs[]
  source_bounds[]  # una riga per parent, chiavi canoniche definite sopra
  native_interval_or_duration: {value_or_start_end, unit, precision}
  competing_period_refs[]
  overlap_relation: none | partial | full | unknown
  period_dispositions[]:
    period_ref
    source_native_duration: {value: number | null, unit, precision, data_gaps[]}
    included_native_duration: {value: number, unit, precision} | null
    excluded_native_duration: {value: number, unit, precision} | null
    treatment_refs[]
    derived_inclusion_result: included | excluded_by_treatment | not_assessed | not_applicable
    assignment_result: assigned_to_institution | not_applicable | not_assessed
    assigned_institution_ref | null
    data_gaps[]
    evidence_refs[]
  aggregation_under_article_6:
    aggregation_purpose
    retained_period_refs[]
    not_added_period_refs[]
    intersecting_native_durations[]: {period_ref, value: number | null, unit, precision, data_gaps[]}
    counted_once_duration: {value, unit, precision, conversion_method, evidence_refs[]} | null
    competent_institution
    institutional_evidence_refs[]
    result: aggregated_non_overlapping | overlap_source_bound_single_count | overlap_not_assessed | not_applicable
  evidence_refs[]
```

In ogni segmento, `period_dispositions[]` deve avere esattamente un elemento per ogni `parent_period_ref`: i `period_ref` sono unici e il loro insieme coincide con quello dei parent; elementi mancanti, extra o duplicati invalidano il segmento. Ogni `treatment_ref` deve risolvere univocamente un `article_12_treatments[]` record con `segment_id` uguale a quello del segmento e `treatment_id` ricalcolato sul preimage corrente; ref duplicati, dangling o cross-segment invalidano il record. Ogni treatment dichiarato deve essere referenziato da almeno una disposition del suo segmento (nessun treatment orfano). Una mutation a qualunque `source_bounds` invalida il `segment_id` e, a cascata, tutti i `treatment_id` e riferimenti derivati; non si accettano hash precedenti.

Vincolo v0.14 di partecipazione esatta: per ciascun `treatment_id`, `participant_period_refs[]` deve coincidere (stesso insieme, univoco e ordinato) con tutti e soli i `period_ref` le cui disposition contengono quel trattamento; `competing_period_refs[]` è un sottoinsieme dei partecipanti. Nessuna disposition può riferire il trattamento da fuori di tale set, e nessun partecipante può omettere il riferimento. Root: obbligatori `contract_schema_version` e `canonicalization_profile`, senza `schema_version`. Segment e treatment: obbligatori `schema_version` e `canonicalization_profile`, entrambi identici ai valori root. Il frammento golden contiene tutti e soli questi campi di versione, è autonomo per ricostruire entrambi gli ID e non richiede inheritance convenzionale.

La validazione strutturale precede la derivazione normativa: parent/bound/disposition cardinality errata, ID/preimage/hash non corrispondente, duplicato, dangling, orfano, cross-segment o participant-set non esatto rende l'intero record invalido (non `not_assessed`). `not_assessed + data_gaps` è riservato a una struttura valida con prova normativa decisiva assente/imprecisa, fonte non disponibile o condizione non valutabile; la mancanza della prova non si codifica come riferimento dangling.

I risultati delle disposition sono output derivati, non input indipendenti. Le quote sono anch'esse derivate e non possono essere impostate indipendentemente: se il risultato è `included`, `included_native_duration` deve coincidere esattamente con la durata sorgente e `excluded_native_duration` vale zero; per `excluded_by_treatment` vale l'opposto; se è `not_assessed`, entrambe sono null e `data_gaps` non è vuoto; per `not_applicable`, entrambe sono null senza gap di valutazione. Se la durata sorgente non è esatta, una disposizione che richiede quote esatte resta `not_assessed`. Derivazione: (a) con struttura e riferimenti validi, evidenza decisiva mancante, regole applicabili incompatibili o conflitto include/exclude senza precedenza esplicita → `derived_inclusion_result=not_assessed + data_gaps`; (b) il trattamento art. 12(3) o (4) esclude quel periodo sulla sola porzione coincidente → `excluded_by_treatment`; (c) periodo non pertinente al beneficio → `not_applicable`; (d) periodo pertinente, tutte le regole decisive risolte e nessuna esclusione applicabile → `included`; (e) art. 12(5) assegna un equivalente → `assignment_result=assigned_to_institution` soltanto se `treatment_refs[]` contiene esattamente un trattamento art. 12(5) strutturalmente valido e il suo `assignment_target` coincide con l'unica istituzione provata dalla regola; se l'assegnazione normativa non è decidibile per evidenza assente, `not_assessed + data_gaps`. Il par. 5 da solo non determina inclusione/esclusione. Art. 12(2) resta aggregazione separata e non sovrascrive la disposizione individuale.

`source_native_duration.value` e ogni valore in `intersecting_native_durations[]` possono essere null se limiti/precisione non determinano una misura: unità/precisione e `data_gaps` restano obbligatori. Solo con `derived_inclusion_result` incluso/escluso e valore sorgente esatto vale `included + excluded = source_native_duration`; non si fabbricano split o conversioni. L'intersezione single-count registra vettori per fonte/unità; `counted_once_duration` è valorizzato solo se una conversione supportata e source-bound produce unità comune, altrimenti null con gap. Per `overlap_source_bound_single_count`, periodi mantenuti/non aggiunti, vettore delle durate intersecate, scopo, istituzione competente ed evidenza sono obbligatori. `period_coordination_result` è derivato e incluso solo se tutte le disposition decisive sono risolte.

Per art. 43(1) il contratto espone due viste source-bound distinte: `theoretical_calculation_period_view` e `actual_calculation_period_view`. Ciascuna include `period_dispositions[]` riferite alle fonti e ai `treatment_id` condivisi, più `applied_article_12_paragraphs: [3,4,5,6]` e risultato ternario per ogni periodo. La vista teorica e quella effettiva conservano le rispettive unità, conversioni legalmente ammesse ed evidenze; differenze di risultato sono esplicite. Il par. 2 non appartiene a queste viste e non viene propagato per art. 43(1); l'aggregazione ex art. 6 resta un output separato. ID/preimage/profilo/versione assenti, dangling, cross-segment o stale hash rendono invalida l'intera struttura; solo una prova normativa sostanziale mancante con tutti gli identificatori validi produce `not_assessed + data_gaps` limitati ai fatti decisivi.

Il record transitorio è valutato per ciascuno Stato e per la relativa data territoriale di applicazione, mai assumendo un'unica data UE:

```text
transitional_applicability:
  basic_regulation_883_87:
    member_state
    territorial_application_date: {date, legal_source_ref}
    contingency_date
    pre_application_period_refs[]
    result: applicable | not_applicable | not_assessed
    evidence_refs[]
    data_gaps[]
  implementing_regulation_987_93: {result, evidence_refs[], data_gaps[]}
  regulation_465_2012_883_87a:
    title_ii_change_caused_by_465_2012: true | false | null
    legislation_before_change
    legislation_after_change
    relevant_situation_unchanged: true | false | null
    within_ten_year_limit: true | false | null
    opt_out_request_date: date | null
    opt_out_effective_date: date | null  # derived by the statutory date rule
    result: old_legislation_continues | new_legislation_applies | not_applicable | not_assessed
    evidence_refs[]
    data_gaps[]
  pension_transitional_987_94_1:
    benefits_due_for_pre_application_period: true | false | null
    contingency_pre_application: true | false | null
    claim_awarded_before_application_date: true | false | null
    prior_leg: {legal_basis, period, amount_result_ref, evidence_refs[]}
    basic_regulation_leg: {legal_basis, period, amount_result_ref, evidence_refs[]}
    comparison: prior_higher | basic_higher | equal | not_assessed | not_applicable
    preserved_result: prior_leg | basic_regulation_leg | not_assessed | not_applicable
    result: both_legs_assessed | not_applicable | not_assessed
    data_gaps[]
```

Artt. 87(1)-(3) Reg. 883/2004 e 93 Reg. 987/2009 restano il percorso transitorio generale; periodi anteriori possono concorrere alla determinazione di diritti sotto il nuovo regolamento, senza creare prestazioni per il tempo anteriore, e i diritti su eventi precedenti restano soggetti al par. 1. L'art. 93 è una regola di coordinamento procedurale: il suo esito si deriva dall'applicazione dell'art. 87 nello stesso Stato e alla stessa data, senza aggiungere un gate relativo a una domanda già liquidata. `claim_awarded_before_application_date` appartiene solo al distinto trigger dell'art. 94(1), non al record dell'art. 87. Art. 87a è valutato separatamente e solo se il cambio di legislazione Titolo II deriva dal Reg. 465/2012; richiede prova della situazione rimasta invariata, limite massimo di dieci anni ed eventuale richiesta di opt-out con `request_date` e data effettiva distinta: richiesta entro il 29-09-2012 compreso → efficacia 28-06-2012; richiesta successiva → efficacia dal primo giorno del mese successivo alla richiesta. La deroga opera al massimo per dieci anni dalla data di applicazione del Reg. 465/2012 e si arresta se la situazione cambia. Non è una regola generica per la decorrenza territoriale. Per art. 94(1), la salvaguardia è valutata solo se la prestazione è dovuta per il periodo anteriore all'applicazione territoriale, l'evento assicurato è anteriore e la domanda non era stata liquidata prima della data di applicazione. Si conservano due gambe temporali distinte: periodo precedente secondo Reg. 1408/71/accordi applicabili e periodo successivo secondo il regolamento base; se il risultato della gamba precedente è maggiore si mantiene quello, se il nuovo risultato è maggiore o uguale si applica la gamba del regolamento base. Se un trigger è falso → `not_applicable`; se ignoto, una gamba non è provata o gli importi non sono comparabili → `not_assessed + data_gaps`. Ogni data territoriale e fatto trigger è source-bound.

#### Conversione e durata sotto l'anno

La durata dell'art. 57(1) e la conversione per aggregazione sono risultati distinti. Art. 13 Reg. 987/2009 è la conversione necessaria per aggregare ai sensi dell'art. 6 Reg. 883/2004; non è un convertitore universale che decide da solo la durata nazionale “inferiore a un anno” dell'art. 57. Il test di durata deve essere attestato sulla base della legislazione/schema applicabile e dei periodi pertinenti dello Stato; `duration_basis`, `duration_assessment_evidence_refs` e `duration_strictly_less_than_one_year: true|false|null` ne tracciano la base. I periodi di altri Stati non entrano nel test del diritto autonomo acquisito considerando soltanto i periodi dello Stato valutato.

Quando una conversione è normativamente necessaria, il record riproducibile contiene:

```text
source_duration: {value, unit}
conversion_required: true | false | null
conversion_purpose: article_6_aggregation | article_52_calculation | not_applicable
source_unit, target_unit, conversion_direction, conversion_method
communication_granularity: aggregate | yearly
scheme_day_basis: 5_day | 6_day | 7_day | not_applicable
conversion_result:
  converted_value, converted_unit
  operation_scope: aggregate | yearly
  steps[]
  annual_maximum_applied
  evidence_refs[]
article_13_fraction_rule, article_13_rounding_rule
article_13_annual_maximum_check
legal_duration_for_article_57: {value, unit}
one_year_comparator: {value, unit, legal_basis_refs[]}
duration_basis, duration_assessment_evidence_refs
duration_strictly_less_than_one_year: true | false | null
```

La durata giuridica dell'art. 57(1) resta distinta dall'eventuale conversione per aggregazione ex art. 6: il comparatore di un anno e la durata effettivamente usata devono avere unità, valori e base normativa/evidenziale espliciti. Art. 13 Reg. 987/2009 non diventa un convertitore universale della soglia nazionale. L'uso in contesto art. 52 non autorizza a estendere art. 13 oltre il proprio ambito: applicare anche art. 43(1), che richiama art. 12(3)-(6) per importo teorico ed effettivo; ogni conversione aggiuntiva deve avere una base specifica, altrimenti `not_assessed`.

Per l'aggregazione ex art. 6, la conversione usa la base comunicata dall'istituzione dello Stato di completamento. Tabella art. 13(1)(b):

| Schema basato su | 1 giorno corrisponde a | 1 settimana | 1 mese | 1 trimestre | massimo giorni/anno |
|---|---:|---:|---:|---:|---:|
| 5 giorni | 9 ore | 5 giorni | 22 giorni | 66 giorni | 264 |
| 6 giorni | 8 ore | 6 giorni | 26 giorni | 78 giorni | 312 |
| 7 giorni | 6 ore | 7 giorni | 30 giorni | 90 giorni | 360 |

Per unità non giornaliere: 3 mesi/13 settimane = 1 trimestre; 1 anno = 4 trimestri/12 mesi/52 settimane; per settimane↔mesi si converte in giorni con la base a sei giorni. Art. 13(1)(d) richiede la conversione dei periodi frazionari alla successiva unità intera più piccola (con frazioni di anno convertite in mesi salvo schema a trimestri); il par. 1(e) richiede poi l'intero superiore quando il risultato convertito contiene una frazione. Sono operazioni diverse, da registrare nei passaggi, non un generico “doppio arrotondamento”. Art. 13(2) limita il totale convertito per anno civile a 264/312/360 giorni (secondo schema), 52 settimane, 12 mesi o 4 trimestri; se il periodo convertito corrisponde al massimo annuo previsto dallo schema d'origine, la conversione non può ridurlo sotto quel massimo. Art. 13(3): conversione in un'operazione se le comunicazioni sono aggregate, anno per anno se sono comunicate annualmente.

#### Diritto autonomo, orchestrazione e output

`autonomous_right_from_state_periods_only` è un record source-bound con `result: true|false|null`, `national_benefit_rule_pack_id`, `national_rule_version`, intervallo di validità, `risk_materialization_date`, periodi nazionali usati, condizioni diverse dalla contribuzione valutate, riferimenti probatori e gap. `risk_materialization_date` è il nome canonico anche per questo sotto-record; non esistono alias `risk_date` o `autonomous_right_result`. La prova determina se il beneficio matura sotto la legge nazionale considerando esclusivamente quei periodi; non equivale al semplice confronto con una soglia contributiva.

Per il par. 3 raccogliere `concerned_institutions[]`, risultato art. 57(1) per ognuna, prova di `all_concerned_institutions_relieved`, `article_57_3_last_state`, prova che le condizioni di quello Stato sono soddisfatte ed `article_57_3_evidence_refs`. Lo Stato residuale richiede evidenza/procedura istituzionale: mai inferirlo dall'ultima data o dall'ordine dell'input. Un'istituzione decisiva non valutata mantiene il par. 3 `not_assessed`.

Per evitare che una dichiarazione di completezza venga attribuita a un insieme diverso da quello valutato, `concerned_institutions_complete` usa `{result, institution_ids[], evidence_refs[]}`. `institution_ids[]` deve essere unico, ordinato per byte UTF-8 e coincidere esattamente con gli `institution_id` di `concerned_institutions[]`; altrimenti l'insieme non è provato e il payer resta `not_assessed + data_gaps`.

Output indipendenti: `national_eligibility_status`; `article_57_exception_status` (`applies`, `does_not_apply`, `excluded_by_57_4`, `not_assessed`); `theoretical_amount_period_inclusion` (`required_by_57_2`, `not_triggered`, `not_assessed`); `pro_rata_amount_status`; `national_payment_obligation_status` (`ordinary_article_52`, `relieved_under_57_1`, `payer_under_57_3`, `not_assessed`). Se l'art. 57 si applica ai periodi dell'altro Stato, `article_57_blocks_article_52_4_condition_iii: true`; non decide da solo gli altri presupposti dell'art. 52(4). Art. 57(4) (Allegato VIII parte 2) esclude l'articolo intero; l'art. 52(5) va valutato separatamente.

`annex_viii_part_2_applicability` è un record source-bound con `result: true|false|null`, `annex_consolidation_version`, `annex_validity_or_applicability_date`, `matched_scheme_entry`, `scheme_match_status` e `annex_evidence_refs[]`. Il valore `false` richiede il controllo dello schema concreto sulla versione applicabile dell'Allegato VIII; non si deduce dalla sola giurisdizione. Il record e il suo booleano non condividono lo stesso livello/identificatore.

Propagazione minima obbligatoria:

```text
article_57_exception_status == applies
  => theoretical_amount_period_inclusion = required_by_57_2
  => national_payment_obligation_status = relieved_under_57_1
     oppure payer_under_57_3 solo dopo il test multi-istituzione

all_concerned_institutions_relieved == true AND article_57_3_last_state provato
  => un solo payer_under_57_3
all_concerned_institutions_relieved == true AND last_state non provato
  => national_payment_obligation_status = not_assessed

article_57_exception_status == excluded_by_57_4
  => theoretical_amount_period_inclusion = not_triggered
     (non attivato dall'art. 57; art. 52(5) resta separato)

pro_rata_amount_status
  => not_assessed/downstream fino al distinto contratto art. 52
```

Logica di decisione minima:

```text
if annex_viii_part_2_applicability.result is true:
    article_57_exception_status = excluded_by_57_4
elif duration_strictly_less_than_one_year is false:
    article_57_exception_status = does_not_apply
elif autonomous_right_from_state_periods_only.result is true:
    article_57_exception_status = does_not_apply
elif duration_strictly_less_than_one_year is true
     and autonomous_right_from_state_periods_only.result is false
     and annex_viii_part_2_applicability.result is false:
    article_57_exception_status = applies
else:
    article_57_exception_status = not_assessed
    data_gaps += only_the_decisive_unknowns
```

Campi condizionali non pertinenti devono essere `not_applicable`, non `null`. Una condizione falsa che esclude art. 57 short-circuita e non richiede dati inutili sugli altri rami. Se art. 57 è applicabile per una o più istituzioni, il par. 3 richiede comunque la valutazione multi-istituzione prima di assegnare un pagatore residuale. Per art. 52(4), conservare come esiti separati Allegato VIII parte 1, artt. 54-55/55(2) e il blocco della condizione (iii); non emettere un singolo booleano “pro-rata waived” senza tutti i presupposti.

#### Regressioni di contratto richieste prima del runtime

- 11 mesi di calendario che, secondo l'unità e la legge provate, equivalgono a un anno; durata <, = e > un anno;
- conversioni giornaliere su basi 5/6/7, conversione settimana/mese, frazioni, unità intera successiva minore ex art. 13(1)(d), intero superiore ex art. 13(1)(e), massimo annuale e salvaguardia del massimo nello schema d'origine;
- comunicazione aggregata contro comunicazione per anno, con output di conversione riproducibile;
- overlap obbligatorio/volontario, non equivalente/equivalente, periodi equivalenti in più Stati e date imprecise ex art. 12(6) vantaggiose/non vantaggiose/non ragionevoli;
- ogni riga della matrice art. 12(2)-(6), inclusi enum `rule`/`resolution`, sovrapposizioni multiple e propagazione dell'esito normalizzato per periodo a calcolo art. 6/52 e art. 43(1);
- overlap parziale obbligatorio/volontario e non equivalente/equivalente con residuo non coincidente conservato; overlap obbligatorio-obbligatorio non risolto dai parr. 3-4; tre o più periodi concorrenti; segmentazione indeterminabile e metodo di conteggio singolo source-bound;
- ID trattamento canonici e univoci, risoluzioni ammesse per rule, riferimenti duplicati/dangling invalidi, serializzazione canonica e risultati byte-stabili sotto tutte le permutazioni dei periodi;
- conservazione delle durate per fonte con unità/precisione diverse; viste distinte teorica ed effettiva ex art. 43(1) che applicano solo i parr. 3-6 e mantengono lineage e gaps distinti;
- profilo/versione di canonicalizzazione e algoritmo `segment_id`; risoluzione derivata dai trattamenti riferiti, senza campo libero contraddittorio; output canonico anche per intervalli imprecisi o basati solo su durata;
- golden preimage/hash per segment e treatment; vettori validi interval/duration/unresolved e rifiuto ibridi; segmenti multi-parent con permutazioni stabili e `source_bounds.period_ref` duplicati/mancanti/extra invalidi; competitor presente/dangling/disposition assente e rigenerazione concatenata segment→treatment;
- record integrato golden con un'unica disposition per parent e trattamento nello stesso segmento; dispositions duplicate/mancanti/extra; treatment cross-segment e refs duplicati/orfani/dangling; mutation del bound che invalida ID e ref a cascata; permutazioni di parent, bound, disposition e ref; profile/schema root mancanti, sconosciuti o mismatched → invalidità strutturale; source, legislazione o evidenza normativa mancanti in record valido → `not_assessed + data_gaps`;
- ricalcolo ID dall'intero frammento root→segment→treatment senza campi ereditati; root contiene solo `contract_schema_version`+profilo, nested contiene `schema_version`+profilo; mismatch/missing/unknown contract profile/schema root/segment/treatment invalida; uguaglianza esatta `participant_period_refs`↔dispositions che referenziano il treatment; invalidità strutturale distinta da fonti/legislazione/evidenze normative mancanti in record valido (`not_assessed + data_gaps`);
- rifiuto di `contract_schema_version` nested e `schema_version` root; `canonicalization_profile` obbligatorio e uguale a root in ciascuno dei tre livelli;
- razionali ridotti e normalizzati (`gcd=1`, denominatore positivo, zero `0/1`), frazioni in input e nei passaggi Art. 13, vettori duration-mode/hash byte-stabili, frazioni equivalenti e arrotondamenti legali espliciti; rifiuto di float, razionali non ridotti/negativi nel denominatore/zero alternativo;
- `human_review_required` obbligatorio e sempre `true`; mancante, falso o disattivato invalida il record e ogni output downstream conserva il gate umano, senza etichettarsi come decisione definitiva;
- matrice root/segment/treatment che rifiuta `contract_schema_version` nei nested, richiede schema/profilo matching in segment e treatment, e rifiuta campi versionati in livello errato; per art. 43(1) ID assente/dangling/cross-segment/stale hash invalida, mentre prova normativa mancante con ID validi produce solo i gap decisivi;
- quote incluse/escluse con precisione per fonte; conservazione obbligatoria solo per disposition risolte; valori null + gap per durata non valutata; intersezioni miste mantenute per sorgente o convertite solo con metodo provato;
- `transitional_applicability` source-bound per data territoriale/giurisdizione secondo artt. 87 e 87a Reg. 883/2004 e artt. 93-94 Reg. 987/2009; casi pre/post-applicazione e pensione non liquidata con salvaguardia dell'importo maggiore quando dovuta;
- golden bytes/hash `{"a":1}` → `015abd7f5cc57a2dd94b7590f04ad8084273905ee33ec5cebeae62276a97f862`; test NFC-equivalenza, collisioni di chiavi normalizzate, null-vs-omesso e permutazioni;
- golden preimage completo e hash `segment_id`, casi intervallo/durata/unresolved, null espliciti, chiavi NFC duplicate e array riordinati;
- matrici di derivazione per ogni rule/resolution, quote incluse/escluse esatte o entrambe null secondo stato, attribuzione art. 12(5) derivata dal singolo trattamento e target validato, esiti contraddittori invalidi; durata sorgente/intersezione nulla con precisione ignota senza valori fabbricati;
- art. 87a solo per cambi Titolo II causati dal Reg. 465/2012, scenario invariato/cambiato, limite decennale, request date al 29-09-2012 e dopo, efficacia derivata 28-06-2012/primo giorno del mese successivo;
- art. 87 senza gate di domanda liquidata; art. 93 derivato per medesimo Stato/data; art. 94(1) tutti i trigger, prestazione dovuta/non dovuta, domanda liquidata/non liquidata, due gambe temporali, importo precedente maggiore, nuovo maggiore, uguale e non comparabile.
- disposizione distinta per ciascun periodo sorgente sullo stesso segmento, trattamento multiplo con ID univoci e ordinamento deterministico; invarianza rispetto all'ordine di input; attribuzione identica per periodo nel richiamo dell'art. 43(1);
- conteggio singolo source-bound con periodi mantenuti/non aggiunti, durata intersecata, scopo di aggregazione, istituzione competente ed evidenza istituzionale; `not_assessed + data_gaps` quando una prova decisiva manca;
- periodo irrilevante per il beneficio, diritto autonomo presente o assente, condizioni nazionali ulteriori, pack/versione fuori validità;
- Allegato VIII parte 2 vero/falso/ignoto; durata o diritto autonomo falsi che short-circuitano; `null` decisivo che produce solo i gap pertinenti;
- più istituzioni: una non valutata, tutte esonerate, ultimo Stato provato/non provato; nessuna inferenza dall'ordine dei dati;
- nessuna propagazione automatica fra eligibility nazionale, importo teorico, pro-rata, riconoscimento, decorrenza o obbligo/primo pagamento;
- art. 57 applicabile blocca solo la condizione 52(4)(iii), mentre gli altri presupposti 52(4) e il ramo 52(5) restano indipendenti.

#### Esito review indipendente v0.2 — 2026-10-15

**NO-GO limitato alla v0.2 esatta.** Il reviewer conferma il nucleo normativo e individua quattro correzioni contrattuali finite, recepite nella candidata v0.3 sopra: (1) separare `period_kind` e `insurance_nature`, consentire relazioni multiple art. 12 e indicare se l'aggregazione ex art. 6 è necessaria ai fini dell'art. 12(2); (2) registrare valori/unità sorgente, risultato e passaggi di conversione, durata legale e comparatore di un anno esplicito; correggere la descrizione degli artt. 13(1)(d)-(e); (3) definire l'applicabilità dell'Allegato VIII parte 2 con versione, schema abbinato ed evidenze; (4) fissare transizioni deterministiche tra eccezione art. 57, importo teorico, obbligo/pagatore e stato pro-rata. Dopo queste correzioni serve un nuovo gate sulla specifica esatta. Nessun GO runtime, modifica Rules/Tests/Engine o accesso a dati personali.

#### Esito review indipendente v0.3 — 2026-10-15

**NO-GO limitato alla v0.3 esatta.** Conversione/durata, Allegato VIII parte 2 e propagazione degli output sono stati chiusi. Restavano due correzioni finite, ora recepite nella candidata v0.4: rendere vincolante la matrice semantica degli artt. 12(2)-(6), con esito normalizzato per periodo e gap solo quando decisivo; canonicalizzare tre riferimenti inconsistenti (`duration`, `risk_date`/`autonomous_right_result`, e booleano-vs-record Allegato VIII). Il nucleo dell'art. 57 è confermato; il GO pre-implementazione resta pendente fino a review indipendente della v0.4. Verifica fonti al 15 ottobre 2026: consolidati EUR-Lex Reg. 883/2004 (31-07-2019) e Reg. 987/2009 (01-01-2018); Reg. 988/2009 introduce art. 57(4), art. 52(5) e sostituisce Allegato VIII con applicazione dal 01-05-2010. Nessun runtime, test eseguibile o dato personale.

#### Esito review indipendente v0.4 — 2026-10-15

**NO-GO limitato alla v0.4 esatta.** Reviewer conferma matrice/enum artt. 12(2)-(6), identificatori canonici, conversioni, art. 43(1), Allegato VIII e short-circuit. Un solo blocker residuo: l'esito unico per periodo e la risoluzione generica dell'overlap non rappresentavano deterministically gli overlap parziali (rimuovevano anche il residuo non coincidente) né gli overlap ex art. 12(2) non risolti dai parr. 3-4. La candidata v0.5 aggiunge segmenti con periodi sorgente, intervalli/durate native, concorrenti, relazione overlap, regola/risoluzione, quote incluse/escluse ed evidenze; gli overlap non prioritizzati richiedono conteggio singolo source-bound o `not_assessed` se decisivi. Aggiunte regressioni su overlap parziali, obbligatorio-obbligatorio, residui e almeno tre concorrenti. Nessun altro blocker normativo. Fonti e limiti confermati come nella review v0.3; nessun runtime, test eseguibile o dato personale. Il nuovo ciclo indipendente sulla v0.5 richiede una decisione utente separata.

#### Esito review indipendente v0.5 — 2026-10-16

**NO-GO limitato alla v0.5 esatta.** L'impostazione su overlap parziali, residui e fallimento chiuso è confermata; resta un difetto di attribuzione: un segmento con più `parent_period_refs[]` ha un solo esito, quindi non rappresenta periodi inclusi/esclusi diversamente, trattamenti concorrenti o il riferimento al trattamento escludente. La candidata v0.6 aggiunge `period_dispositions[]` per singolo periodo sorgente, `treatment_id` univoci, `treatment_refs[]`, ordine deterministico delle regole 3-6 prima dell'aggregazione ex par. 2 e invarianza rispetto all'ordine di input. Il single-count registra periodi mantenuti/non aggiunti, durata intersecata, scopo, istituzione ed evidenza; in assenza di prove decisive resta `overlap_not_assessed + data_gaps`. Regressioni richieste: overlap parziali con esito per periodo, tre concorrenti e trattamenti multipli, single-count source-bound con test d'invarianza e propagazione per periodo ex art. 43(1). La review non approva Knowledge, Rules, Tests, Engine o calcoli; il gate sulla candidata v0.6 resta pendente.

#### Esito review indipendente v0.6 — 2026-10-16

**NO-GO limitato alla v0.6 esatta.** Restano quattro blocker: esito single-count riuscito assente dall'enumerazione; ID/riferimenti dei trattamenti non integralmente definiti né canonici; durata nativa per fonte non rappresentabile con unità diverse; viste distinte teorica ed effettiva per art. 43(1) assenti. La candidata v0.7 aggiunge enum `overlap_source_bound_single_count`, ID SHA-256 da JSON canonico, integrità referenziale e ordinamento serializzato senza introdurre priorità legali, durata nativa source-specific con conservazione delle quote, e due viste ex art. 43(1) limitate ai parr. 3-6. Regressioni richieste comprendono duplicati/dangling/permutazioni, esito single-count supportato e non supportato, unità miste, viste teorico/effettivo distinte e output canonico. Scope review limitato ai consolidati EUR-Lex 2018/2019; nessuna autorizzazione Knowledge/Rules/Tests/Engine o calcolo. Nuovo gate indipendente sulla v0.7 pendente.

#### Esito review indipendente v0.7 — 2026-10-16

**NO-GO limitato alla v0.7 esatta.** Le viste teorica/effettiva e il single-count sono chiusi; restano gap nella canonicalizzazione/versione degli ID, nella coerenza fra trattamenti e disposizioni, nella rappresentazione di quote incerte/unità miste e nell'applicabilità transitoria. La candidata v0.8 definisce il profilo `fo-art57-c14n-v1`, generazione stabile degli ID segmento/trattamento, integrità dei riferimenti, risoluzioni derivate dai trattamenti, output canonico anche quando i confini non sono date esatte, conservazione condizionata alle disposizioni determinate e viste source-bound delle durate miste. Aggiunge `transitional_applicability` per Stato/data territoriale e artt. 87/87a Reg. 883/2004 e 93-94 Reg. 987/2009, incluse le condizioni della doppia valutazione pensionistica e della salvaguardia. Regressioni richieste: edge case canonicalizzazione/ID; conflitti treatment/disposition; durata non valutata senza valori inventati; single-count a unità miste; scenari pre/post 1-05-2010 e salvaguardia. Il consolidato è strumento documentale, non testo autentico GU né prova di vigenza 2026. La review non approva Knowledge, Rules, Tests, Engine o calcoli. Gate v0.8 pendente.

#### Esito review indipendente v0.8 — 2026-10-16

**NO-GO limitato alla v0.8 esatta.** Quattro finding: (1) il profilo di canonicalizzazione e gli ID mancavano della struttura preimage e dei vettori hash interoperabili; (2) il risultato di una disposition era ancora scrivibile indipendentemente dai trattamenti referenziati; (3) valori sorgente/intersezione non potevano essere null con data gap; (4) l'art. 87a era generalizzato oltre il trigger del Reg. 465/2012 e l'art. 94(1) non separava le due gambe temporali. La candidata v0.9 ha aggiunto versioni/schema e preimage/hash, derivazione deterministica, nullability source-bound e record separati. Fonti EUR-Lex consultate: Reg. 883/2004 consolidato 31-07-2019, artt. 87/87a; Reg. 987/2009 consolidato 01-01-2018, artt. 93/94. I consolidati sono strumenti documentali, non provano da soli la vigenza 2026. Nessuna approvazione Knowledge/Rules/Tests/Engine/calcoli.

#### Esito review indipendente v0.9 — 2026-10-16

**NO-GO limitato alla v0.9 esatta.** Il reviewer ha individuato cinque correzioni finite recepite nella candidata v0.10: (1) specificare senza ambiguità preimage, vettore completo/hash e forma di escaping JSON; (2) derivare quote incluse/escluse e assegnazione ex art. 12(5) dai trattamenti, rendendo `assignment_target` un input validato e l'output univoco; (3) separare art. 87 da art. 94 quanto al gate della domanda liquidata e derivare art. 93 dallo stesso Stato/data dell'art. 87; (4) rendere esplicita la data di richiesta/effective date dell'opt-out art. 87a e la regola temporale; (5) definire per art. 94(1) trigger della prestazione dovuta, due gambe e confronto deterministico (precedente maggiore: precedente; nuovo maggiore o pari: regolamento base). La review è limitata ai consolidati EUR-Lex 2018/2019 e non certifica l'applicabilità normativa al 2026. Nessun GO runtime né autorizzazione a modifiche Knowledge/Rules/Tests/Engine o calcoli; il gate v0.10 resta pendente.

Fonti di controllo: [Reg. 987/2009 consolidato al 1° gennaio 2018](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02009R0987-20180101), artt. 12, 13, 43, 93 e 94; [Reg. 883/2004 consolidato al 31 luglio 2019](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02004R0883-20190731), artt. 6, 52, 57, 87 e 87a. Verifica documentale: 16 ottobre 2026. I testi autentici restano quelli pubblicati nella Gazzetta ufficiale.

#### Esito review indipendente v0.10 — 2026-10-16

**NO-GO limitato alla v0.10 esatta.** Il reviewer ha rilevato tre difetti finiti recepiti nella v0.11: (1) il golden `segment_id` mescolava bound di intervallo e durata, in contrasto con le modalità ammesse; (2) mancavano corrispondenza biunivoca e ordinamento deterministico dei record `source_bounds[]` rispetto a `parent_period_refs[]`; (3) il golden `treatment_id` referenziava un competitor esterno ai parent del segmento. La v0.11 rende le modalità mutualmente esclusive, invalida bound mancanti/extra/duplicati, ordina per `period_ref` UTF-8, limita i competitor ai parent dotati di disposition e ricalcola entrambi i vettori/hash. Nessun ulteriore rilievo sostanziale nel perimetro normativo esaminato; fonti limitate ai consolidati EUR-Lex citati, senza certificazione dell'applicabilità 2026. Gate indipendente esatto v0.11 pendente; nessun GO Knowledge/Rules/Tests/Engine/calcoli.

#### Esito review indipendente v0.11 — 2026-10-16

**NO-GO limitato alla v0.11 esatta.** I golden sono conformi e gli hash ricalcolati coincidono. Restano due correzioni contrattuali finite recepite nella v0.12: materializzare nel grammar del segmento `source_bounds[]` e nel record treatment il relativo `segment_id`; fissare cardinalità e integrità referenziale esatte (una disposition unica per ogni parent e solo quelle, treatment ref univoci same-segment, nessun treatment orfano/dangling/cross-segment, invalidazione a cascata dopo mutation dei bound). Aggiunto un frammento golden integrato e regressioni su cardinalità, mutation, permutazioni e versioni ignote. Nessun GO runtime né autorizzazione Knowledge/Rules/Tests/Engine/calcoli; le fonti restano le snapshot EUR-Lex citate e non certificano applicabilità 2026. Gate v0.12 pendente.

#### Esito review indipendente v0.12 — 2026-10-16

**NO-GO limitato alla v0.12 esatta.** Gli hash sono corretti e i campi v0.11 sono materializzati, ma restano tre ambiguità recepite nella candidata v0.13: il record integrato deve esporre profilo/schema root e segment-local uguali per consentire il ricalcolo senza inheritance; i periodi partecipanti al trattamento devono coincidere esattamente con le disposition che lo referenziano; i riferimenti strutturalmente invalidi devono invalidare il contratto, mentre `not_assessed + data_gaps` resta riservato a dati normativi/probatori mancanti in una struttura valida. v0.13 aggiunge `participant_period_refs[]`, uguaglianza esplicita del profilo/versione, frammento golden autonomo e regressioni su mutation a cascata/partecipanti e distinzione invalidità-gap. Gate indipendente esatto v0.13 pendente; nessun GO a Knowledge/Rules/Tests/Engine/calcoli o applicabilità 2026.

#### Esito review indipendente v0.13 — 2026-10-16

**NO-GO limitato alla v0.13 esatta.** Incidenza partecipanti/disposition, frammento integrato e hash risultano corretti. Due correzioni finite recepite nella v0.14: fissare senza contraddizioni i campi root (`contract_schema_version` e profilo soltanto) rispetto ai campi locali segment/treatment (`schema_version` e profilo), con uguaglianza esplicita per tutti i livelli; distinguere schema/profilo contrattuale mancante/sconosciuto/incompatibile (record strutturalmente invalido) da fonti, legislazione o evidenze assenti in struttura valida (`not_assessed + data_gaps`). Aggiunte le regressioni corrispondenti. Nessun GO runtime/Knowledge/Rules/Tests/Engine/calcoli o applicabilità 2026; gate v0.14 pendente.

#### Esito review indipendente v0.14 — 2026-10-16

**NO-GO limitato alla v0.14 esatta.** Binding root/segment/treatment e hash sono confermati, ma la riga schema di `article_12_treatments[]` omette profilo/versione locali e art. 43(1) mescola ID mancanti con prove mancanti nello stesso esito. La v0.15 aggiunge i campi locali al record treatment, vieta `contract_schema_version` nei nested, e distingue invalidità per ID/profilo/schema/riferimenti non validi da `not_assessed + data_gaps` per sola prova normativa sostanziale mancante a struttura valida. Regressioni positive/negative richieste per i tre livelli e art. 43(1). Hash rigenerati per v0.15; gate indipendente esatto v0.15 pendente, nessuna approvazione runtime.

#### Esito review indipendente v0.15 — 2026-10-16

**NO-GO limitato alla v0.15 esatta.** Un solo difetto editoriale/di grammar: la riga combinata in tabella qualificava `canonicalization_profile` come root-only, mentre le regole dettagliate e i vettori lo richiedono anche in segment/treatment. La v0.16 separa le due righe: `contract_schema_version` solo root; profilo richiesto ai tre livelli e identico. Gli altri controlli passano, inclusa distinzione invalidità strutturale/prova mancante art. 43(1) e SHA-256 ricalcolati. Gate indipendente esatto v0.16 pendente; nessun GO runtime o per Knowledge/Rules/Tests/Engine/calcoli.

---

## Ultimo micro-incremento completato — V4.14g

**Titolo:** Primo mese di eligibility path-specific — alternativa post-1995 71 anni/5 effettivi
**Stato:** `done` — GO normativo limitato post-implementazione, tentativo 3/3
**Tipo:** functional

### Obiettivo

Implementare la ricerca deterministica del primo mese supportato di eligibility per il solo percorso post-1995 alternativo: età 71/71a1m/71a3m e cinque anni di contribuzione effettiva senza figurativi, dipendenti FPLD/AGO, gestione singola confermata, pack 2026-2028. Il reviewer normativo ha dato GO limitato al contratto path-specific. Il risultato deve restare distinto da una prima data complessiva e da decorrenza/pagamento.

### Piano

1. Accettare solo storia mensile completa e source-bound di accrediti, con unità/tipo originali e cumulo effettivo verificabile; nessuna proiezione dopo l'ultimo mese provato.
2. Scansionare i mesi con i requisiti del pack per ciascun anno, restituendo il primo mese eleggibile solo per il ramo a 71 anni/5 effettivi.
3. Restituire `null` + `data_gaps` su buchi, sovrapposizioni, unità o figurativi ambigui, coorte/gestione non confermate, cessazione non verificata, freshness scaduta o evidenza oltre il pack.
4. Aggiungere regressioni sintetiche sui confini temporali/contributivi e sottoporre il diff al reviewer nel tentativo 3/3.

**Fuori scope:** prima data complessiva fra tutti i rami; percorso a 20 anni con soglia d'importo; profili speciali, altre gestioni, ES/UE; giorno esatto se le prove sono mensili; importo, riconoscimento, decorrenza e pagamento; contribuzione futura e workspace.
**Verifica:** 19 test eligibility + 11 freshness; confini 2026/27/28, storia incompleta, date malformate/future, unità/tipi, figurativi, cessazione, coverage profilo, as_of esplicita e human-review marker. Reviewer normativo: GO limitato, ciclo post-implementazione tentativo 3/3. Roadmap audit, planner JSON Schema, execution guardrails, `py_compile` e `git diff --check` passano.
**Stop condition:** il risultato è denominato esclusivamente “primo mese di eligibility — percorso post-1995 alternativo”; non deve apparire come prima data complessiva o data di pensionamento/pagamento. Nessun mese oltre l'evidence o il pack può essere stimato.

**Gate normativo:** il gate pre-implementazione ha escluso la prima data complessiva (NO-GO) e autorizzato limitatamente il ramo path-specific (GO). Nel ciclo post-implementazione, i tentativi 1/3 e 2/3 hanno prodotto NO-GO circoscritti, tutti corretti; il tentativo 3/3 ha dato GO limitato al diff rivisto. V4.14g è `done`; la timeline complessiva V4.14 resta `blocked`.

**Contratto implementato:** `search_first_post_1996_alternative_eligibility_month` accetta snapshot cumulativi source-bound, consecutivi da 2026-01, con unità originale unica `years`, tipo originale e figurativi esplicitamente esclusi. Richiede periodi mensili completi, evidenza datata della coorte e cessazione, copertura source-bound del profilo su tutta la history e `as_of_date` esplicita. L'output include `as_of_date` e `human_review_required: true`; non converte unità, non proietta oltre le osservazioni e resta solo path-specific, senza giorno o data complessiva.

---

## Incremento precedente completato — V4.14e

**Titolo:** Italian pension-law validity checkpoint for 2026-2028
**Stato:** `done`
**Tipo:** audit normativo documentale, nessuna nuova regola.

### Piano

1. Verificare la base normativa italiana successiva alla snapshot Normattiva restituita con vigenza 2026-09-09: L. 199/2025, art. 1, comma 185, e decreto direttoriale attuativo MEF-Lavoro 19-12-2025, pubblicato in G.U. n. 301/2025.
2. Confrontare solo il perimetro già approvato di pensione di vecchiaia ordinaria FPLD/AGO per dipendenti con età 67/67a1m/67a3m e, per coorte contributiva post-1995, alternativa 71/71a1m/71a3m nel 2026-2028.
3. Registrare fonte legislativa primaria, atto attuativo vincolante, fonte amministrativa esplicativa e deroghe non coperte nella nota Knowledge; sottoporre il confronto a reviewer normativo indipendente.
4. Non cambiare rule pack o engine, non estendere il GO alle deroghe/profili speciali e non sbloccare la timeline V4.14.

**Esito fonti:** la L. 199/2025 è fonte legislativa primaria; il decreto direttoriale MEF-Lavoro 19-12-2025 è atto attuativo vincolante. Il combinato quadro prevede incremento di un mese nel 2027 e tre mesi nel 2028; la circolare INPS 28/2026 ne riepiloga l'applicazione e specifica deroghe e comparti speciali. Per l'alternativa a 71 anni, la tabella puntuale è confermata dall'INPS, ma gli atti storici che producono il valore base 71 non sono stati ricostruiti qui. La provenance del rule pack resta un gap; nessuna modifica al pack in questo audit.
**Esito gate:** GO limitato indipendente esclusivamente per la documentazione della gerarchia delle fonti e la registrazione dei gap, dopo due correzioni editoriali; nessuna ricertificazione del rule pack, nessun nuovo GO eseguibile e nessuno sblocco di V4.14.
**Verifica:** review indipendente, roadmap audit, planner JSON Schema, execution guardrails e `git diff --check` passati. Test runtime non applicabili: nessun rule pack o codice modificato.
**Stop condition:** tracciabilità storica del valore 71 e provenance normativa diretta del rule pack restano gap per ogni uso o estensione che richieda copertura completa. `V4.14` resta `blocked`.

Nota Knowledge: `family-office-knowledge/pensions/pension-timeline-events-it-es-eu.md`.

---

## Ultimo micro-incremento completato — V4.14f

**Titolo:** Italian eligibility rule-pack legal provenance traceability
**Stato:** `done`
**Tipo:** audit abilitante Knowledge → Rules → Tests → Engine.

Ricostruire la catena delle disposizioni e degli atti attuativi che sostiene i requisiti annuali del rule pack `it.inps-old-age-eligibility.2026-2028.v2`, soprattutto la base dei 71 anni; integrare riferimenti ufficiali source-bound nel pack e rendere il consumer fail-closed su fonti e periodi mancanti. Aggiungere test sintetici di source-period/version binding; non alterare valori o scope.

- Fuori scope: ampliamento a gestioni o categorie speciali, calcolo pensionistico individuale, timeline completa, importi, date di riconoscimento/pagamento e accesso al workspace.
- Done quando: catena ufficiale legislativa/attuativa documentata e revisionata; pack provenance allineata senza cambiare valori non approvati; regressioni sintetiche passano e i consumer falliscono chiuso sui gap di fonte/periodo.
- V4.14 rimane `blocked` fino a un gate autonomo sulla timeline completa.

### Piano ed esito V4.14f — 2026-10-13

La ricostruzione documentale collega D.L. 201/2011 art. 24, gli incrementi cumulativi 2013/2016/2019, i decreti di pausa 2021/2023/2025-2026, la circolare INPS 62/2018 e la catena 2027-2028. La review indipendente ha inizialmente dato due NO-GO circoscritti; i finding sono stati corretti e il terzo tentativo, dopo verifica del percorso parser contro il test passato, ha restituito GO limitato per questo incremento.

Il consumer verifica gli ID e i ruoli obbligatori, separa efficacia giuridica da copertura pack e confronta lo schedule eseguibile con gli schedule fonte INPS; date ISO invalide e periodi invertiti falliscono chiuso. Una regressione verifica 70 anni + 3/4/5 mesi source-bound = 71 e i confini 2026-2028. Suite eligibility/freshness: 22 test passati; roadmap audit, planner schema, execution guardrails, `py_compile` e `git diff --check` passati. GO limitato solo alla provenance e allo screening ordinario IT FPLD/AGO a data candidata. Valori e perimetro non ampliati; nessuna timeline, importo, riconoscimento, decorrenza o pagamento individuale è approvato. V4.14 resta `blocked`.

---

## Ultimo micro-incremento completato — V4.14d

**Titolo:** Event-level pension timeline normative support matrix
**Stato:** `done`
**Tipo:** audit normativo documentale, nessuna regola eseguibile.

### Piano

1. Verificare fonti normative primarie e fonti amministrative ufficiali IT, ES e UE distinguendole, con data di consultazione e periodo/ambito dichiarato.
2. Aggiungere la matrice Knowledge per `eligibility_date`, `requirements_met_date`, `official_recognition_date`, `economic_effective_date` e `first_cash_payment_date`; distinguere l'evento computabile dalla prova amministrativa o bancaria.
3. Sottoporre la sola matrice a review normativa indipendente. Ogni evento o profilo non sufficientemente supportato resta `null` con `data_gaps`.
4. Chiudere solo V4.14d; non sbloccare V4.14 e non aggiungere regole, servizi o date calcolate.

**Esito gate:** GO limitato del reviewer normativo sulla matrice dopo la revisione delle fonti. Riferimenti a Reg. 987/2009 art. 48 aggiunti per la notifica delle decisioni; data di consultazione e vigenza restituita di Normattiva esplicitamente separate. Il gap italiano successivo al 2026-09-09 rimane aperto. Nessuna timeline individuale è approvata.

**Fuori scope:** rule pack, codice engine, importi, proiezione di date, decisioni individuali e accesso a `family-office-workspace/`.
**Verifica:** review delle fonti, roadmap audit, planner schema, execution guardrails e `git diff --check`; nessun test runtime previsto per questo slice documentale.
**Stop condition:** rilievo normativo materiale o fonte/periodo non verificabile mantiene il micro-incremento aperto e la timeline bloccata.

La matrice verificata con limiti/gap è in `family-office-knowledge/pensions/pension-timeline-events-it-es-eu.md`.

---

## Stato operativo increment corrente

## Completamento incremento precedente

V4.14w-z-c — Deterministic pension entitlement timeline v2 validator/builder

**Stato w-z-c:** `done`
**Tipo:** `functional`

### Domanda familiare

Quali evidenze source-bound sono già presenti per ciascuno dei cinque eventi della timeline, e quali restano da verificare prima di una decisione amministrativa?

### Piano e task envelope

- **Obiettivo:** validare e serializzare il contratto candidato `pension-entitlement-timeline/v2` senza derivare alcuna data o importo.
- **Scope:** servizio Engine, test sintetici del builder/validator, documentazione di stato e decision log; input/output JSON solo come riferimenti e metadati di provenance, con dati personali ammessi esclusivamente nel workspace.
- **Fuori scope:** nuove fonti o regole, modifica di Knowledge/Rules, accesso al workspace reale, integrazione optimizer/bridge, eleggibilità individuale, riconoscimento, decorrenza, primo pagamento e importi.
- **Write set:** `family-office-engine/src/family_office_engine/services/pension_entitlement_timeline.py`, test unitari dedicati, roadmap, questo documento, decision log e planner.
- **Test command:** `.venv\Scripts\python.exe -m pytest tests/unit/test_pension_entitlement_timeline_builder.py tests/unit/test_pension_entitlement_timeline_contract.py` seguito dalla suite Engine completa.
- **Stop conditions:** schema o semantica v2 non validabile; evidenza con gap bloccanti marcata supportata; data/evento o copertura fuori intervallo half-open; qualsiasi richiesta di calcolo o nuova interpretazione normativa.

### Output, assunzioni, provenance e prossima azione

- **Output:** snapshot v2 validato oppure `blocked`/`not_assessed` con `null` e `data_gaps` già dichiarati dall'input.
- **Assunzioni:** riferimenti e digest sono verificati contro file sintetici nel workspace; la validazione non autentica il contenuto legale né sostituisce la review umana.
- **Provenance:** ogni evidenza supportata conserva riferimento, digest, autorità, giurisdizione, versione e intervallo di applicabilità; nessun testo sorgente viene copiato nel repository.
- **Prossima azione:** se il gate tecnico passa, mantenere V4.14 bloccata e preparare soltanto il successivo gate integrato exact-hash; non selezionare downstream prima della chiusura documentata.

### Esito tecnico w-z-c — 2026-11-15

Il validator/builder deterministico `pension_entitlement_timeline.py` vincola le prove `not_applicable` e le fonti dell'amount basis alla copertura dello snapshot: `as_of_date` coincidente, stati di copertura `covered` e nessun data gap. I finding P1/P2 della review precedente sono corretti senza modificare schema, Knowledge, Rules o semantica normativa. Test mirati: 40 passed, 21 subtest; suite Engine: 950 passed, 465 subtest, zero failure/errori/skipped. Il reviewer tecnico indipendente ha restituito PASS sul diff esatto e ha ripetuto i mirati. Audit roadmap, guardrail, schema planner e diff-check superati. w-z-c è `done` solo nel perimetro tecnico; V4.14 resta `blocked` fino al gate integrato.

## Completamento incremento precedente: V4.14w-z-f

**Stato:** `done` nel solo perimetro evidence-only public consumer compatibility. Final technical review PASS sul diff exact-hash; reviewer confirmed all previous fail-closed boundaries and `not_assessed` output status. Hash: pro-rata `166cc5aa91e7d2a5d6fea8cee6f8db0be127419dab98d1ace42f35f8dc30f33a`, coordination `bd7fa6234cad20d695db6682ec575660524ce62a8f573396fa356262ca6b5484`, regression `a6ddb725d3eb86d07064487600bfbc3477d5dbfd6f38147fa9d92d305c0a33de`. Focused suite 106 passed +267 subtests; complete Engine 975 passed +480 subtests, 0 failure/error/skip. No CLI/default/latest activation or new legal output. V4.14 remains `blocked`.

## ID e titolo storico

V4.14w-z-h - Source-bound timeline producer integration

## Stato storico

`done`

**Tipo:** `functional`
**Dipendenza:** V4.14w-z-g is `done` as an audit with exact-hash NO-GO; w-z-h is the single authorized bounded remediation.

### Domanda familiare

Can the deterministic producer connect source-bound IT/ES/EU evidence to the five-event timeline while preserving unknowns as null and blocking gaps?

### Piano e task envelope

- **Obiettivo:** correct the selector-provenance finding by binding explicit temporal inputs and executing the approved selector inside the public producer, then preserve the original fail-closed source-bound timeline behavior.
- **Scope:** all 15 event/jurisdiction paths; exact candidate ID, digest and period derived from the internal selector call; half-open `valid_to` normalization; evidence-role separation; source drift/conflict/path/digest failure; downstream null propagation.
- **Fuori scope:** Knowledge/Rules/schema changes, new legal interpretation, personal facts, individual legal outcomes, amounts, payments, personal workspace access and CLI activation.
- **Test:** reachable positive synthetic setup before each adverse mutation; focused producer/source-gate/timeline/consumer/pension-income tests; full Engine suite with 0 failures/errors/skips; roadmap audit, planner schema, guardrails and diff-check.
- **Review:** one independent technical review and one exact-new-version normative review after technical PASS, each at most 300 seconds; no retries on the same hash.
- **Stop condition:** semantic/rule/schema change required, unsupported result propagation, failed/skipped tests, or NO-GO/PENDING; keep V4.14 blocked and end the cycle.
- **Architecture:** conditional GO for a standalone producer and internal 15-branch assessment aggregated to five v2 events. Preserve selector/service/builder ownership and schema. Current IT pack-version mismatch, absent ES loaded-time digest, jurisdiction aggregation and global pension-income path remain explicit limits.
- **Esito precedente:** technical NO-GO exact-hash; 53/53 files matched at start/end. The producer trusted a caller-constructed selector mapping without proving selector execution or binding temporal inputs. Baseline tests repeated that shape and missed the boundary.
- **Autorizzazione precedente (2026-11-21):** ciclo v0.2 fermato sul NO-GO tecnico; finding e hash restano storici e immutabili.
- **Candidato v0.2 esaminato:** manifest [`v4.14w-z-h-producer-review-manifest-v0.2.md`](roadmap/v4.14w-z-h-producer-review-manifest-v0.2.md), SHA-256 `8CA7E73B5A34B7EB55C3B4A4FCEA3A73B065B552EBBB26DA7BEA25E3DEE7D945`; technical NO-GO exact-hash, 15/15 hash iniziali/finali verificati. La provenienza del selector è corretta; resta il finding che i gap del selector per input mancanti/malformati/contraddittori vengono sovrascritti con `source_version_missing`. Il reviewer ha eseguito 11 test mirati; suite Engine 986/0/0/0.
- **Autorizzazione corrente (2026-11-21):** l'utente autorizza un ciclo distinto per il solo finding di propagazione gap. Nessuna modifica normativa, a Rules, Knowledge o schema; un passaggio implementativo, test mirati e suite completa, una review tecnica exact-new-hash e solo dopo PASS una review normativa sullo stesso hash, una finestra da 300s ciascuna. Stop su failure/skip, hash drift, NO-GO/PENDING o ampliamento scope; V4.14 resta blocked.
- **Candidato v0.3 congelato:** manifest [`v4.14w-z-h-producer-review-manifest-v0.3.md`](roadmap/v4.14w-z-h-producer-review-manifest-v0.3.md), SHA-256 `0705C886811EA812945F894397E61764D2F40145373A541B094A280675A6FA39`; 15/15 hash verificati. Producer 11/11 test mirati; Engine 986/0/0/0; audit roadmap, schema planner, guardrails, model routing e diff-check verdi.
- **Review tecnica:** PASS exact-hash; reviewer ha verificato i 15 hash iniziali/finali e confermato la distinzione tra gap temporali e mismatch sorgente. Nessun finding bloccante.
- **Review normativa:** LIMITED GO exact-hash sul solo perimetro di propagazione; 15/15 hash iniziali/finali, nessuna conclusione legale nuova.
- **Stato finale:** `done` solo per w-z-h. Tutti gli eventi restano `not_assessed`, date/payer/importi null, data_gaps bloccanti e revisione umana richiesta. V4.14 rimane `blocked`; nessun downstream è stato selezionato.

## ID e titolo legacy

V4.15b — Source-bound RITA fund-stream intake and validation.

### Gate precedente chiuso: V4.14w-z-e

**Stato:** `done` nel solo perimetro del contratto source/version selector non attivato, dopo LIMITED GO exact-hash v0.9. SHA-256 manifest `883DF37FBA2926804AD36E6E4E7D6455D53DA02FE4C044D08460D52BCEEF0256`; reviewer ha attestato 31/31 hash iniziali/finali e nessuna modifica. 17 test mirati source-gate/reconciliation passati dal reviewer; i sei test citation-index non sono stati riproducibili nel sandbox del reviewer per errore di creazione directory temporanee. Evidenza locale supportata gi? registrata: focused 23 + 7 subtest e Engine 966 + 472 subtest, 0 failure/error/skip. Nessun consumer ? stato attivato e nessuna determinazione individuale approvata.

## Piano attivo V4.14w-z-f

- **Domanda:** i consumer pubblici EU selezionano e vincolano le versioni Rules/Knowledge approvate in modo riproducibile, senza fallback o inferenze?
- **Obiettivo:** adottare nel consumer pubblico il selector approvato da w-z-e, mantenendo compatibilit? evidence-only e fail-closed sui pack/digest/periodi v11.1.1 e v12.1.1.
- **Scope:** individuare consumer pubblici e call sites; integrare il selector per versioni e digest approvati; regressioni per entrambi i periodi, confini, drift e input mancanti; review tecnica indipendente e suite Engine completa.
- **Fuori scope:** nuove interpretazioni, widening dell'output, date individuali, eligibility, riconoscimento, decorrenza, importi, payer o pagamenti; `latest` o fallback permissivi; dati personali. Ogni semantica normativa nuova torna a T4 exact-hash.
- **Stop condition:** mismatch del contratto approvato, consumer che produce output giuridici non coperti, regressione di `null + data_gaps`, suite o review tecnica non conclusiva.
- **Write set:** consumer EU pubblico, test unitari/integrati pertinenti, roadmap, current-next, decision log e planner.
- **Test command:** focused tests per consumer/selector, poi suite completa `family-office-engine`; governance roadmap, planner schema, guardrails e diff-check al gate.

## Stato legacy

`done`

## ID e titolo storico
V4.14w-z-b - EU pension consumer compatibility with Rules v11 and Annex v0.3

## Stato storico
`done`

**Esito w-z-b:** binding tecnico completato con loader exact-hash per Rules v11/Article 57 v0.29 e Annex VIII v0.3, finestra `[2019-08-01, 2026-11-15)`, output pubblico evidence-only e fail-closed. Test mirati 78/0/0/0 + 257 subtest; suite Engine 934/0/0/0 + 463 subtest; review tecnica indipendente PASS. Knowledge/Rules approvati invariati; nessun GO normativo o timeline individuale. V4.14 resta blocked. Il successivo lavoro documentato è w-z-c, non implementato o selezionato in questa sessione.
### Historical note: V4.14w-j closure

V4.14w-j è chiusa nel perimetro Knowledge v0.28 / Rules v7 esaminato exact-hash. Le review normative e tecniche sono GO; suite mirate 92/0/0/0 e suite Engine completa 836/0/0/0. Roadmap audit, planner schema, execution guardrails e diff-check passano.

V4.14w, V4.14 e V4.15 restano bloccate per prerequisiti distinti su Art.57(3), Annex VIII e timeline pensionistica. Il GO locale w-j non chiude o sblocca i parent. Non selezionare incrementi a valle: il prossimo piano deve individuare il micro-incremento minimo sul più antico blocker secondo la roadmap.

**Esito storico w-b, corretto e chiuso:** il NO-GO v0.25 aveva individuato il riferimento sintetico `synthetic-institutional-art57` assente nel registry del sample; il ciclo autorizzato ha aggiunto la voce sintetica e la regressione public-builder. Knowledge v0.24 resta invariato; nessuna nuova semantica o accesso a dati personali.

### Piano V4.15b

1. Primo candidato e corrective pass completati; 14 test mirati e suite Engine 795/0/0/0 riprodotti.
2. Review tecnica exact-version post-fix NO-GO: vedi finding sopra e decision log.
3. Non effettuare ulteriori fix/retry finché l'utente non autorizza un nuovo ciclo; mantenere V4.15 bloccata finché V4.14 e gli altri prerequisiti del composer non risultano soddisfatti.

### Storico — V4.14b eligibility ordinaria

Il GO riguarda soltanto una regola deterministica di sola eligibility per il percorso ordinario di vecchiaia di dipendenti FPLD/AGO, con una sola gestione/ambito confermato e requisiti soddisfatti nel 2026-2028. Per la coorte con prima contribuzione anteriore al 1996: eta 67 / 67a1m / 67a3m e 20 anni qualificanti. Per la prima contribuzione dal 1996: le stesse eta e 20 anni qualificanti piu pensione mensile documentata almeno pari all'assegno sociale mensile applicabile documentato, oppure eta 71 / 71a1m / 71a3m e 5 anni di contribuzione effettiva, esclusa quella figurativa.

L'evidenza source-bound richiesta comprende DOB, coorte, categoria di gestione/rapporto confermata, storia contributiva datata o totali validati, importo e soglia documentati per il percorso contributivo ventennale e cessazione documentata. Sconosciuti, fuori periodo, eccezioni, piu gestioni o aggregazioni estere/UE producono `null` con `data_gaps`, mai un esito negativo.

Il dedicated eligibility pack e il service sono completati con GO normativo limitato post-fix e validazione pack fail-closed. Non calcolano importi e non emettono riconoscimento, decorrenza economica o primo pagamento. Il pack importi esistente e il consumer legacy `work_exit_feasibility` restano separati e non modificati. V4.14b è `done`; V4.14 resta `blocked` dal NO-GO sul contratto completo.

Il gate post-fix ha dato GO limitato sul downgrade temporale e una seconda review scoped ha dato GO limitato sulla freshness. L'incremento resta aperto per il perimetro V4.14 più ampio; nessuno dei due esiti approva la timeline pensionistica.

## Avanzamento verificato — 2026-10-11 (note storiche della prima fase, prima dell'aggiunta del pack eligibility)

- Knowledge aggiornato con fonti INPS, BOE, EUR-Lex 883/2004 e 987/2009 verificate il 2026-10-11.
- Rule pack di coordinamento UE versionato v2 per il perimetro 2026; pack pensione ordinaria spagnola v2 con copertura della transizione della base reguladora fino al 2036.
- 58 test mirati e di regressione passano: overlap IT/ES non classificato, status assicurativo spagnolo non confermato e date pensionistiche fuori validità bloccano l'esito; art. 57 sotto un anno non produce pro-rata automatico; il 2037 fuori schedule fallisce chiuso.
- L'ultimo reviewer ha dato NO-GO circoscritto: il dossier EU poteva risultare `complete` con candidate date 2039 fuori dal rule pack 2026. Il consumer ora produce gap su date fuori periodo o mancanti/invalide.
- Il gate indipendente autorizzato ha dato GO limitato: il consumer declassa entrambe le prestazioni a `not_assessed_rule_pack_period` quando le date mancano o escono dalla validità del pack; nessun blocker sul diff circoscritto. Il reviewer non ha rieseguito i test; il parent ha verificato 58 test mirati. Questo non approva la timeline completa.
- Freshness runtime implementato per quattro rule pack pensionistici attivi: provenance HTTPS ufficiale, giurisdizione/disposizioni e date di recupero/review obbligatorie; scadenza massima 90 giorni; sei consumer pensionistici fail-closed. `fo planning pension-sources audit` è locale/no-network e il wizard `review` aggiorna solo le date dopo conferma umana. Il report del 2026-10-11 risulta `fresh` per 4/4 pack. `fo release check` esegue l'audit come controllo indipendente anche con unit regression disattivata e fallisce se la freshness è bloccata; 69 test focalizzati passano.
- Review normativa indipendente scoped sulla freshness: GO limitato dopo una finestra estesa, sulla base di review statica; il reviewer non ha rieseguito i test. Il gate è limitato ai quattro pack dichiarati e non approva la timeline V4.14.
- Perimetro escluso dalla freshness V4.14 dopo review normativa: i pack contributivo V4.4 e tax V4.6a/V4.6b hanno consumer distinti e non sono coperti da questo gate; richiedono governance separata. Il contratto gap-aware dei cinque eventi è formalizzato nello schema, ma il calcolo della timeline completa, gli importi e i relativi stream restano fuori dal GO limitato; V4.14 resta `blocked`.

## Roadmap

`docs/roadmap/roadmap-v4b-work-transition.md`

## Perimetro freshness V4.14

### Aggiornamento corrente — 2026-10-11

Le note storiche qui sotto che riportano quattro pack e sei consumer descrivono il perimetro precedente all'aggiunta dell'eligibility italiana. La copertura effettiva è ora di cinque pack e sette consumer diretti (sei servizi pensionistici e il proiettore del reddito da lavoro); l'audit locale ha riportato 5/5 fresh. Il reviewer indipendente ha dato GO limitato dopo i fix; il pack è fail-closed, source-bound e version-driven. Lo schema [`pension-entitlement-timeline/v1`](../schemas/pension-entitlement-timeline.schema.json) formalizza i cinque eventi separati, richiedendo `null`+`data_gaps` per eventi non valutati e fonti per date supportate, senza implementare calcoli. La suite aggiornata passa 81 test. V4.14b è `done`; il GO non autorizza importi o timeline e V4.14 resta `blocked` dal NO-GO sul contratto completo.

Il freshness gate V4.14 copre soltanto i quattro pack pensionistici dichiarati. Sono esclusi e non devono essere classificati `fresh` o `stale` senza un audit dedicato: `family-office-rules/italy/2026/pension-contribution-deduction.json` (consumer contributivo V4.4, contribution-deduction), `family-office-rules/cross-border/it-es-pension-tax-classification.json` (consumer tax-classification V4.6a) e `family-office-rules/cross-border/spanish-pension-net-it-resident.json` (consumer gross-to-net tax V4.6b). Per questi pack serve una governance separata con scope proprio, contratto di metadati delle fonti e decisione esplicita su consumer e release gate.

V4.14b è chiusa per il perimetro abilitante descritto sopra. V4.14 resta `blocked`: il contratto completo e l'implementazione della timeline attendono un GO normativo indipendente separato. Nessuna data non supportata può essere sostituita con la cessazione dal lavoro.

Le righe precedenti che riportano quattro pack e sei consumer sono storiche e descrivono la prima attivazione. Il perimetro vigente è cinque pack/sette consumer; i tre pack V4.4/V4.6a/V4.6b elencati restano esclusi.

## Obiettivo

Rimuovere il NO-GO normativo di V4.14 con un perimetro pensionistico supportato, regole e fonti versionate, e un controllo periodico che blocchi l'uso di fonti prive di provenance o oltre la data di revisione.

## Scope

- Aggiornare Knowledge e rule pack da fonti primarie, registrando giurisdizione, atto/articolo, `retrieved_on`, validità giuridica e validità del pack come metadati distinti.
- Limitare l'Italia a gestioni/requisiti dimostrati; versionare le regole spagnole per periodo; correggere il coordinamento UE secondo Reg. 883/2004 artt. 50, 52, 56 e 57.
- Definire nel contratto timeline date distinte per eleggibilità, requisiti computazionalmente soddisfatti, riconoscimento ufficiale, decorrenza economica e primo pagamento.
- Implementare test e un audit locale deterministico che richieda revisione almeno ogni 90 giorni e alla pubblicazione di modifiche ufficiali rilevanti; `review_due` superata o provenance mancante blocca l'uso della regola.
- Lasciare date/importi non supportati come `null` con `data_gaps`; nessuno stream inizia per default alla `work_cessation_date`.

## Fuori scope

- Bridge, RITA, decumulo, simulazione e optimizer (V4.15–V4.18).
- Nuove formule/aliquote pensionistiche senza approvazione normativa indipendente e fixture sintetiche.
- Importazione o lettura dei dati personali del workspace.
- Qualsiasi uso di LLM per calcolare importi o decorrenze.

## Prerequisito V4.13

V4.13 è chiusa il 2026-10-11 con GO limitato post-review e 131 test focalizzati. I suoi output restano consapevolmente parziali: IRPEF nazionale lavoro-only è illustrativa; payroll netto, contributi del lavoratore, detrazioni/addizionali, TFR futuro, matching Fon.Te e montante INPS mensile senza precisione/periodicità supportata rimangono `null`/gap. V4.14 non può riempire tali gap per inferenza né consentire che una timeline bloccata alimenti un optimizer.

## Piano e gate

1. Correggere Knowledge → Rules → Tests per i rilievi NO-GO, con fonte primaria e periodo per ogni requisito e coordinamento.
2. Definire i campi di freshness (`reviewed_on`, `next_review_due`) senza confonderli con `valid_from`/`valid_to`, che descrivono l'applicabilità normativa del pack.
3. V4.14c freshness audit è implementato e ha GO limitato scoped: comando locale senza rete, sette consumer fail-closed, release gate bloccante, revisione massima 90 giorni e trigger umano immediato su modifiche ufficiali. V4.14c è chiuso insieme alla dipendenza V4.14b; il prossimo gate resta la timeline V4.14, ancora bloccata.
4. Implementare la timeline solo dopo il GO indipendente, mantenendo distinti i cinque eventi e null/gap per riconoscimento, decorrenza o pagamento non derivabili.
5. Se resta un gap materiale, mantenere V4.14 bloccata e non collegare la timeline a bridge o optimizer.

## Verifiche e stop condition

- Test sintetici per fonti mancanti/scadute/future, cambio ufficiale, regole fuori periodo, art. 57, periodi sovrapposti e date di pagamento non supportate.
- Il controllo di freshness deve fallire in modo chiuso quando `next_review_due` è superata; non effettua né dichiara monitoraggio automatico della rete.
- Nessuna regola eseguibile prima del gate Knowledge → Rules → Tests → Engine.
- Fermarsi se le fonti non distinguono in modo verificabile requisito, decorrenza e pagamento o se manca una base/precisione necessaria; non sostituire le evidenze con un'aliquota o una data presunta.
- Nessun accesso ai dati personali in `family-office-workspace/` durante questa fase di pianificazione/review.
- L'audit periodico non equivale a certificazione INPS/Seguridad Social o a riconoscimento amministrativo del diritto.

**Checkpoint v0.4 (2026-11-07):** ledger F6AC74CF8DD4976405D91BA91D9537727903A24F67699C925CE03DBBCEFEA197, schema 136A6EC69CEEB314BD2BA423373DC34580F4ACA2F5E9B09B4C8EAD5704F790FC, test 4E97561A026916C90047D18CEF20F018118838E0D83D19C93C5877707A709EC. Locator SE-1 2009 p.57 e test esatto entry/versione; focused 7/0/0/0, suite completa 848/0/0/0, schema valida, audit roadmap OK. Review finale Sol/xhigh GO limitato 12/12 hash; w-p è `done` nel solo perimetro source-ledger.

**Esito review finale v0.4 (2026-11-07):** NO-GO, 11/12 hash. Il reviewer conferma la correzione SE-1 p.57, il mapping esatto delle 26 entry/versioni e i test; blocca il pacchetto perch? lo schema v0.3 non corrisponde all hash immutabile atteso C42BAC3F8547263105E62275F439ECC977E17C5E16DB0566071BCE85FE404C45 (corrente 756D1332769E63D951C0992EF5B84D4FE74442A12F143E1FCD89528847539525). V4.14w-p ? blocked; eventi 6/6 consumati, nessun altro ciclo autorizzato.

**Nuovo ciclo (2026-11-07):** autorizzati un correttivo e una review. Il candidato schema v0.3 con soli identificatori/titolo downgraded da v0.4 riproduce il digest storico C42BAC3F8547263105E62275F439ECC977E17C5E16DB0566071BCE85FE404C45. Nessuna modifica al ledger/test v0.4; suite e review finale seguiranno.

**Checkpoint ripristino baseline (2026-11-07):** schema v0.3 ripristinato esattamente a C42BAC3F8547263105E62275F439ECC977E17C5E16DB0566071BCE85FE404C45. Focused 7/0/0/0, suite Engine 848/0/0/0; schema v0.3 e v0.4 validi. v0.2/v0.3/v0.4 e Rules/runtime hash allineati. Review finale exact-version del v0.4 invariato pendente; w-p resta in_progress.

**Esito finale (2026-11-07):** Sol/xhigh GO limitato, 12/12 hash corrispondenti. Schema v0.3 ripristinato al digest storico C42BAC3F8547263105E62275F439ECC977E17C5E16DB0566071BCE85FE404C45; v0.4 immutato. Test mirati 7/0/0/0, suite Engine 848/0/0/0; governance verde. w-p ? chiuso solo per il ledger non decisionale. V4.14w e V4.14 restano bloccati; il GO non abilita matching o conclusioni individuali.


### Esito finale V4.14b-k - review attempt 3/3

Sol/xhigh LIMITED GO exact-hash finale, entrambi gli hash invariati. b-k e done nel solo perimetro CLI evidence-only. Focused 41/81; suite Engine 925 passed + 453 subtests, 0 failures/errors/skips; governance OK. V4.14 resta blocked sul gate integrato IT/ES/UE.


### V4.14w-x chiusa - audit exact-currentness Annex VIII Part II

Sol/xhigh LIMITED GO exact-hash; i quattro artefatti esaminati sono invariati. Regulation (EU) 2026/2359 modifica Annex VIII Part I, non Part II. La catena ufficiale enumerata supporta Part II invariata e assenza IT/ES fino al 2026-11-14 incluso: intervallo half-open `[2019-08-01, 2026-11-15)`. Il GO chiude solo l?audit documentale; non approva matching, eligibility o consumer.

### Piano attivo V4.14w-y

1. Aggiungere Knowledge evidence contract/schema v0.3 e Rules v11 versionati, senza modificare v0.2, v10 o il catalogo v0.4.
2. Limitare la currentness a `[2019-08-01, 2026-11-15)`; dal 2026-11-15 mantenere `not_assessed + data_gaps`.
3. Testare i confini 1/2 e 14/15 novembre, la modifica Part-I-only, gli atti successivi e che l?assenza IT/ES non implichi eligibility.
4. Eseguire suite Engine completa 0/0/0, review normativa exact-hash e controlli di governance.
5. Chiudere solo w-y; V4.14 resta bloccata fino all?integrazione deterministica della timeline IT/ES/UE e al relativo gate integrato.


**Checkpoint w-y review:** LIMITED GO exact-hash per Knowledge v0.3/schema e Rules v11; tre finding circoscritti ai test sintetici (ramo OJ non isolato, helper hard-coded, boundary 2026-11-16 assente). Una correzione test-only e una review finale exact-hash restano necessarie; V4.14 rimane bloccata sul gate integrato.


**Chiusura w-y:** LIMITED GO esatto sul contratto Knowledge v0.3/schema e Rules v11; dopo i tre fix circoscritti, LIMITED GO exact-hash anche sul test aggiornato. Focused 6 e suite Engine 931, con 0 failure/error/skip; governance verde. Il test ? sintetico e non certifica il runtime. Versioni v0.2/v10 e catalogo v0.4 invariati. Il parent V4.14 resta bloccato; il passo successivo deve affrontare il gate integrato di fonti/contratti e timeline IT/ES/UE, senza trasferire i GO limitati di w-y.


### V4.14w-z - piano attivo

Review normativa indipendente exact-hash del pacchetto integrato prima dell'implementazione: matrice dei cinque eventi; schema candidato `pension-entitlement-timeline/v2`; Rules pensionistici IT, ES e UE, incluso Rules v11; servizi deterministici e regressioni pertinenti. Il gate deve mostrare per ogni evento/giurisdizione fonti, periodo, limiti e output `null + data_gaps` quando mancano basi.

Il verdetto autorizza soltanto il passaggio successivo dell'integrazione deterministica, non la chiusura V4.14. NO-GO/PENDING si chiude solo come audit e seleziona il correttivo minimo del finding pi? antico. Nessun dato personale o calcolo individuale.


### Esito V4.14w-z e piano attivo w-z-a

Il gate integrato Sol/xhigh ? NO-GO exact-hash 13/13. Il blocker pi? antico ? la Knowledge matrix: versione e data review non allineate ai pack attuali, nessuna matrice evento?percorso?ID/versione Rule Pack?intervallo?granularit?. Sequenza minima registrata: (a) versionare la matrice Knowledge, (b) collegare consumer EU a Rules v11/v0.3 con regressioni pubbliche, (c) implementare il validatore/builder deterministico pubblico per v2 e i cinque eventi. Nessuna timeline individuale fino al gate integrato.

**w-z-a:** Knowledge-only, documento nuovo immutabile. Per ogni evento e IT/ES/UE indicare fonti/ruoli, pack e periodo, output attuale (screening, mese, validator-only o nessun consumer) e gap stabile; non promuovere screening o mese a data esatta. Richiedere review Sol/xhigh exact-hash e suite Engine completa prima di chiudere lo slice.


### Esito V4.14w-z-a e prossimo predecessore

V4.14w-z-a ? chiusa con LIMITED GO exact-hash sul solo evidence contract e sull?integrazione nel citation index. CLI 32 citazioni/29 documenti/31 contratti/16 gap; test mirati 7/7; suite Engine 931/0/0/0. Nessuna semantica eseguibile o data individuale ? approvata. Dopo audit roadmap, il prossimo predecessore eleggibile ? w-z-b: consumer pubblico collegato a Rules v11 e Knowledge Annex v0.3. Poi servir? w-z-c per il builder/validator v2; solo il gate integrato successivo potr? rivalutare la chiusura V4.14.

### w-z-e verification and review status - 2026-11-15

Candidate artifacts: Knowledge matrix v0.3, Italian Rules v3, updated citation catalog and source/version references. Historical matrix v0.2 and Rules v2 remain unchanged. All 15 event/jurisdiction rows remain `null + data_gaps`. Focused tests: 10 passed. Supported full Engine suite: 953 passed, 465 subtests, 0 failures, 0 errors, 0 skipped.

The exact candidate is frozen in [`v4.14w-z-e-review-manifest.md`](roadmap/v4.14w-z-e-review-manifest.md), SHA-256 `ED26EC952C75AE53247A6C78DBCBFDD9CD2276D1625A6E25FBEEC96232EEAFEB`. Both authorized Sol/xhigh review attempts ended PENDING after their 120s + final 120s windows, without verdict or reviewer-attested final hashes. Local verification confirms 17/17 hashes still match; this is not a review verdict. The review budget is exhausted: `human_review_required`, no further automatic retry. w-z-e is blocked; w-z-f and the parent gate remain blocked by predecessor order.


**Review resumption (2026-11-15):** the previous thread had no rollout and could not be resumed. The user authorized another review; fresh final thread `01a1df87-2a74-73b3-ad7e-70f5158dcf71` is now active on the unchanged manifest `ED26EC952C75AE53247A6C78DBCBFDD9CD2276D1625A6E25FBEEC96232EEAFEB` and same scope/timebox. No further retry after this attempt.


**Final review outcome (2026-11-15):** fresh authorized thread `01a1df87-2a74-73b3-ad7e-70f5158dcf71` ended PENDING after both windows. No verdict or reviewer-attested final hashes. Parent local hash check 17/17 matches manifest `ED26EC952C75AE53247A6C78DBCBFDD9CD2276D1625A6E25FBEEC96232EEAFEB`, which is not a review result. `human_review_required`; no further automatic review.


**Authorized review retry (2026-11-15):** user authorized one additional attempt on unchanged manifest `ED26EC952C75AE53247A6C78DBCBFDD9CD2276D1625A6E25FBEEC96232EEAFEB`, same scope, with a single 300-second total timeout. If unresolved, no further retry.
### w-z-h candidate verification checkpoint

Manifest [`v4.14w-z-h-producer-review-manifest-v0.1.md`](roadmap/v4.14w-z-h-producer-review-manifest-v0.1.md), SHA-256 `9AD205F75923889EE5ACA70209DADA505D12674640BCE15DF877A80B2544AAEF`, 53 files; 53/53 hashes match. Focused producer/source-gate/timeline/consumer/income tests passed; full Engine suite 984 tests, zero failures/errors/skips. Technical review is active on this exact candidate. Domestic IT/ES pack bindings remain fail-closed; V4.14 stays blocked.


## ID e titolo storico
V4.14w-z-i ? Italian v3 source and runtime readiness gate

## Stato storico
in_progress (increment 1 of up to 3 user-authorized increments); review-only prerequisite; no runtime change authorized before verdict.

### Domanda familiare
Possiamo collegare in modo verificabile il percorso di screening pensionistico italiano al timeline source-bound senza promuovere un rule pack non ancora approvato o colmare soglie non supportate?

### Piano e task envelope
- Audit roadmap gi? eseguito e PASS; V4.14 resta il predecessore pi? antico incompleto.
- Sottoporre a review normativa indipendente exact-hash il pack it.inps-old-age-eligibility.2026-2028.v3, la matrice Knowledge v0.6, i ruoli/periodi delle fonti ufficiali e il confine con il consumer IT v2.
- Mantenere esplicita la lacuna della soglia dell'assegno sociale 2027?2028; nessun risultato individuale o inferenza temporale.
- Nessuna modifica runtime prima di un verdetto; dopo GO, rieseguire audit di sequenza e valutare un micro-incremento tecnico distinto.

### Gate e verifica
- Manifest esatto: roadmap/v4.14w-z-i-italian-source-runtime-review-manifest-v0.1.md.
- Review-only: test runtime non applicabili prima del verdetto. Un eventuale incremento tecnico successivo richieder? mirati Italian/producer e suite Engine completa 0/0/0.
- NO-GO/PENDING o hash drift arrestano il ciclo; V4.14 resta blocked. Nessun discendente selezionato.


## V4.14w-z-i ? esito review (2026-11-21)
**Stato:** done come audit exact-hash NO-GO; manifest SHA-256 E4260DA560297F315BFA17A9FC151A81B88412187DAE05855D6666A68048D596; 7/7 hash iniziali/finali coincidenti. Il reviewer ha confermato i requisiti 2026?2028 generali e la soglia sociale 2026, ma ha rilevato eccezioni 2027?2028 dei commi 186?190 non rappresentate in Rules v3, provenance incompleta per la pubblicazione Legge 199/2025 e record fonte senza provision_periods. Il loader v2 non pu? consumare v3 con un cambio ID. Nessun file ? stato modificato dal reviewer; V4.14 resta blocked.

## ID e titolo storico
V4.14w-z-j ? Italian adjustment-exception source contract in Knowledge

## Stato storico
in_progress (incremento 2 di massimo 3 autorizzati); candidato Knowledge-only in attesa di review normativa exact-hash. Rules e Engine invariati.

### Domanda familiare
Quali condizioni source-bound del biennio 2027?2028 possono cambiare il requisito anagrafico applicabile, e quali dati devono restare sconosciuti finch? non sono documentati?

### Piano
- Creare una nota Knowledge immutabile sulle fonti ufficiali e sui commi 185?190 della Legge 199/2025.
- Distinguere legislazione primaria, guida INPS, pubblicazione, applicabilit? e consultazione.
- Esplicitare gap per classificazione gravosa/usurante, APE Sociale, art. 24(7), soglia assegno sociale 2027?2028 e prova individuale.
- Sottoporre solo il bundle Knowledge-only exact-hash a review normativa indipendente. Nessun Rules/Engine change senza GO e nuovo piano.

### Verifica
Manifest: family-office-engine/docs/roadmap/v4.14w-z-j-italian-exception-knowledge-review-manifest-v0.1.md; SHA-256 4b111274098862197b99b17afe48dde0b0dec76c825175621e1c3091de6f3813. Review-only; nessun test runtime applicabile prima di un eventuale incremento Rules/Engine. Audit roadmap, schema planner e guardrail richiesti a chiusura.

## V4.14w-z-j ? esito review (2026-11-21)
**Stato:** done, LIMITED GO solo per la nota Knowledge v0.1. Manifest SHA-256 4B111274098862197B99B17AFE48DDE0B0DEC76C825175621E1C3091DE6F3813; 5/5 hash iniziali/finali. La nota distingue legge primaria e guidance INPS, descrive l'incremento 2027?2028 e le esclusioni 186?190, e lascia art.24(7), soglia 2027?2028, prova individuale e timeline come gap. Nessun GO a Rules/Engine o V4.14.

## ID e titolo storico
V4.14w-z-k ? Source-attested Italian adjustment profile guard

## Stato storico
in_progress (incremento 3 di massimo 3 autorizzati); implementazione tecnica fail-closed.

### Domanda familiare
Possiamo evitare che uno screening pensionistico usi requisiti 2027?2028 solo perch? un flag booleano dichiara assente un profilo di eccezione?

### Piano
- Per candidati 2027?2028, richiedere un envelope di evidenza verificata, con classificazione esterna del profilo, data di riferimento, copertura che includa la data candidata e source refs.
- Se evidenza mancante, contraddittoria o fuori copertura, restituire not_assessed + data_gaps; non calcolare le eccezioni.
- Conservare pack Rules v2 e tutti i calcoli esistenti; nessuna attivazione del pack v3.
- Aggiungere regressioni sintetiche pubbliche, eseguire mirati e suite Engine completa, poi review tecnica exact-hash.

### Verifica
Test mirati Italian old-age eligibility; suite Engine completa a 0 failure/errori/skipped; roadmap audit, schema planner, execution guardrails, routing e diff-check.

### V4.14w-z-k ? verifica implementazione e bundle
Il servizio richiede ora per i candidati 2027?2028 un envelope esterno verificato con classificazione no_qualifying_exception, as_of_date non futura, copertura della data candidata e source refs; il solo flag booleano produce not_assessed + adjustment_profile_evidence_missing_or_unverified. Le ricerche mensili passano la propria data as-of al controllo. Nessuna eccezione ? calcolata e Rules v2 resta invariato. La nota Knowledge ? stata aggiunta al citation catalog con la fonte primaria GU e la guidance INPS; la regressione corpus ora attende 34 documenti. Mirati: Italian 33/33, citation 7/7; suite Engine: 987 pass, 0 failure/error/skip. Manifest tecnico family-office-engine/docs/roadmap/v4.14w-z-k-italian-adjustment-profile-review-manifest-v0.1.md, SHA-256 1537b4837a8775257f5737b602f4fbb62057c793caca87dabbab097db8ddedf8 (6 file). Review tecnica exact-hash e governance di chiusura restano pendenti.

### V4.14w-z-k correzione bounded v0.2 (2026-11-21)
Il NO-GO tecnico v0.1 ha identificato una copertura insufficiente nei due consumer mensili: il profilo esterno era verificato solo alla data `search_as_of`, pur potendo essere riportato un primo mese osservato precedente. Una correzione circoscritta impone ora copertura dell'intera storia osservata dal 2026-01-01 e aggiunge regressioni su entrambi i consumer, per envelope valido solo all'ultimo giorno e per copertura che inizia dopo il primo mese osservato. Mirati: Italian 34/34 e citation index 7/7; suite Engine 988/0/0/0. Manifest nuovo v0.2, SHA-256 `a4ccee798e2cf66e4bad6a249699836b71d7a87194846ca0c569d60be1d32284`, 6 file; review tecnica exact-hash PASS. Stato w-z-k `done` nel solo scope tecnico; V4.14 resta `blocked`.

**Esito finale w-z-k v0.2:** review tecnica exact-hash PASS, 6/6 hash iniziali/finali; entrambe le regressioni mensili confermate. Roadmap audit, schema planner, execution guardrails, model-routing validator e `git diff --check` passano. Incremento chiuso `done` solo nel proprio scope tecnico; autorizzazione utente per tre incrementi esaurita, nessun discendente selezionato, V4.14 ancora `blocked`.

## V4.14w-z-l - Italian exception source-to-rule contract (incremento 1/3)

**Stato:** `in_progress`; candidato Knowledge + Rules non attivo. V4.14 resta `blocked`.

La candidate v0.2/v4 e il manifest exact-hash sono stati preparati; tutti i nove hash corrispondono. Il test del contratto Rules v4 passa (5 test). I test mirati combinati passano (12) solo con esecuzione elevata; la suite completa in tale contesto esegue 993 test ma fallisce `test_output_cannot_escape_workspace`, poich? il confine workspace cambia con i permessi elevati. In esecuzione sandbox i test citation-index non riescono a creare directory temporanee per ACL Windows. Inoltre `roadmap_audit` riporta w-z-h come incremento corrente, in contrasto con la selezione w-z-l.

Per la stop rule non ? stata inviata la review normativa e non ? stato selezionato alcun discendente. Riprendere solo dopo aver risolto l'ambiente dei test e riconciliato il selettore della roadmap; nessuna attivazione Engine o chiusura V4.14.

## ID e titolo storico
V4.14w-z-l - Italian exception source-to-rule contract

## Stato storico
`in_progress`


## V4.14w-z-m - Distinguere i requisiti amministrativi comma 187 (incremento 2/3)

**Stato:** `in_progress`; Knowledge v0.3 + Rules v5 candidati, non attivi. V4.14 resta `blocked`.

### Domanda familiare
Quale requisito anagrafico 2027-2028 e' descritto per le diverse condizioni esterne del comma 187, e quali casi restano da verificare dall'INPS?

### Piano e limiti
- Registrare la distinzione amministrativa della Circolare INPS 28/2026: gravosi sette-su-dieci (66 anni e 7 mesi), gravosi sei-su-sette (67 anni), faticosi/pesanti secondo i periodi INPS (66 anni e 7 mesi).
- Trasferire le condizioni a Knowledge v0.3 e Rules candidate v5, con fonte INPS esplicita e fonte primaria Legge 199/2025; non inferire condizioni personali o determinazioni.
- Rimuovere il valore base unico dal blocco eccezioni e modellare le tre branche in modo separato; soglia e rami non supportati restano gap. Preservare v2/v3/v4.
- Aggiornare citation index e test sintetici; freeze manifest nuovo e review normativa exact-hash prima di ogni consumer increment.

### Gate
La review w-z-l ha attestato 9/9 hash e restituito NO-GO per la soglia comune errata. La fonte INPS pubblica requisiti differenziati per il 2027-2028; nessun runtime change. Suite corrente: 12 mirati e 993 complete passati.

## ID e titolo storico
V4.14w-z-m - Distinguere i requisiti amministrativi comma 187

## Stato storico
`in_progress`


## V4.14w-z-n - Correggere le alternative del D.Lgs. 67/2011 (incremento 3/3)

**Stato:** `in_progress`; Knowledge v0.4 e Rules v6 candidati, non attivi. V4.14 resta `blocked`.

### Domanda familiare
Per i lavori faticosi e pesanti, quali periodi alternativi considera la fonte vigente e come restano da provare senza classificazione automatica?

### Piano e limiti
- Registrare la modifica primaria della legge 232/2016 art.1(206)(b) al D.Lgs. 67/2011 art.1(2): 7 anni negli ultimi 10 oppure almeno meta' della vita lavorativa complessiva; il comma 3 esclude periodi totalmente figurativi dal computo.
- Creare Knowledge v0.4 e Rules candidate v6 con ramo `any_of`, fonte primaria della modifica e guidance INPS correttamente limitata al periodo 2027-2028.
- Preservare candidati v2-v5 e service v2-only; nessun calcolo di anzianita', classificazione personale, esito o attivazione.
- Testare branche, fonti/periodi, metadati del catalogo, gap e rifiuto runtime; congelare manifest e chiedere review normativa exact-hash.

### Gate
Review w-z-m: NO-GO exact-hash (12/12); la congiunzione dei due periodi era pi? restrittiva della fonte e mancava la legge primaria di modifica. Suite prima della correzione: mirati 12, Engine 998, tutti verdi. Nessun file ? stato modificato dal reviewer.

## ID e titolo storico
V4.14w-z-n - Correggere le alternative del D.Lgs. 67/2011

## Stato storico
`in_progress`


## V4.14w-z-n - Correggere le alternative del D.Lgs. 67/2011 (incremento 3/3 autorizzato)

**Stato:** `blocked`; il candidato Knowledge v0.4 / Rules v6 non e' attivabile. V4.14 resta `blocked`.

Review normativa exact-hash NO-GO sul manifest `v4.14w-z-n-heavy-work-alternative-periods-review-manifest-v0.1.md`, hash `C6269E2845E09FD45AE018E5C15BF0A9CCF2FA10D05757AE4DFF89EA32259639`, 14/14 hash iniziali e finali. Il reviewer conferma la fonte primaria legge 232/2016, i periodi alternativi in Rules v6, la regola di computo del comma 3 e le et? amministrative INPS. Finding: Knowledge v0.4 ha una riga tabellare ancora cumulativa che contraddice la sezione corretta; il test v6 non asserisce la formulazione della tabella e non rileva il conflitto. Nessun file ? stato modificato dal reviewer.

Il limite dei tre incrementi autorizzati ? raggiunto. Non si seleziona una nuova versione n? si attiva Engine senza una nuova autorizzazione. Se ripreso, correggere la tabella Knowledge e aggiungere una regressione che rigetti la congiunzione, quindi generare nuovi hash e richiedere una review indipendente.

## V4.15d and V4.15 checkpoint

Windows gate 20261121-172042-e7ace2d1, 2026-11-21 17:20 UTC: Rules v6 6/6, citation index 7/7, Engine 1008/1008, zero failures/errors/skips. Service, golden tests and selector regression predate the run. The audit confirms the ADR scope and the non-promotion of hypothetical pensions. V4.15d and V4.15 are done within the financial projection scope.

## V4.18a audit closure

## Stato audit V4.18a
`done`

Audit V4.16-V4.18 determinism, seed reproducibility, pruning/budgets, metric basis, pension event separation, performance, privacy and regressions.

V4.17 closed on Windows gate `20261121-191502-80c1e7e8`: Rules 6/6, citation 7/7, Engine 1028/1028, zero failure/error/skip.

V4.15e closed on Windows gate `20261121-174220-30571681`: Rules 6/6, citation index 7/7, Engine 1013/1013, all 0 failure/error/skip. V4.16 depends on V4.15e, V4.15, V4.3 and V4.5. Pension entitlement evidence is optional and remains source-bound; financial assumptions cannot populate it.

Windows full gate: `.\family-office-bootstrap\planning\run-v414-windows-gate.ps1 -RepoRoot (Get-Location).Path -FullSuite`.

V4.18 is done after Windows gate `20261121-193328-d75b29e6`: Rules 6/6, citation 7/7, Engine 1036/1036, 0 failure/error/skip. Its bounded financial review passed on the exact six-file bundle.

Audit checkpoint: baseline and seeded permutation stress are deterministic and tested; optimizer limits aggregate evaluation to 1,000,000 candidate-month-trial-variant steps and 20 sensitivity variants; candidate generation is capped at 500. Inputs and output remain scenario-only, net income/tax are separate declared cash-flow lines, and hypothetical pension streams require scenario tags and provenance. Caller contract: `monthly_net_income` and `monthly_net_amount` must exclude any tax amount supplied separately as `monthly_declared_tax`, avoiding double subtraction. Candidate grid exclusions and horizon gaps are explicit. Synthetic tests only; no personal data. No legal, tax, or entitlement rule changed.

Scenario service regressions: 23 passed. The bounded selector regression accepts V4.18a with V4.18 done and rejects V4.18 blocked. Gate `20261121-195241-12d66ceb` passes preflight, Rules 6/6, citation 7/7 and Engine 1036/1036, with zero failures/errors/skips. V4.18a is closed.

## ID e titolo storico
V5.3 - Supported-question taxonomy

## Stato storico
`done`

Checkpoint di handoff V4B->V5. V4.20 si e chiuso sul gate Windows `20261121-220726-8d7ef9ad`: preflight PASS, Rules 6/6, citation-index 7/7, Engine 1048/1048, zero failure/error/skip. V4B e `done`; V5 e la roadmap attiva come richiesto dal gate finale V4.20.

V5.3 non viene riaperto: il catalogo tassonomico e i tre tool V4.19 sono stati integrati e testati; tutti gli incrementi V5, incluso V5.12a, sono gia `done`. La roadmap V6 resta `deferred` e i suoi incrementi elencati sono anch'essi gia completati. Non c'e un incremento funzionale aperto da selezionare; prima di proseguire serve una nuova voce di roadmap approvata con obiettivo e dipendenze esplicite.

## ID e titolo
V4.21b - Regole versionate 2027 e gate normativo

## Stato
`in_progress`

Chiusura2026-11-28: gate integrato originale V4.14 GO indipendente sul manifest858022291aaa6c68ba817905060371748fb7c028a5b57f01bfb3bc36ffccd49a,58/58hashiniziali/finali;runnerWindowscorrente20261128-134901-3b653088:Engine1102/Rules6/citazioni7,zero failure/error/skip. Nessuna fonte,Rules o runtime modificati per chiudere. I checkpoint datati seguenti restano storico.

### Checkpoint recupero 2026-11-22

V4.14 resta blocked e il recupero non e' concluso. V4B attiva, V5 done nel proprio scope, V6 deferred. La review integrata v0.1 ha restituito NO-GO tecnico e parent. La terza review autorizzata ha restituito NO-GO tecnico sul candidato v0.2 (21/21 hash stabili). I finding sono corretti localmente in v0.3; gate Windows corrente: Engine 1064/1064, Rules 6/6, citazioni 7/7, zero failure/error/skip. Il candidato v0.3 non ha approvazione indipendente; budget esplicito 3/3 esaurito, nessuna quarta review automatica. Restano i requisiti originali scenario-driven e il mapping Paese/membro/prestazione. Esito e acceptance test: [v4.14-recovery-gate-result.md](roadmap/v4.14-recovery-gate-result.md).

### Checkpoint ripresa 2026-11-24

La nuova autorizzazione supersede lo stop storico a3eventi. Integrazioni per persona/Paese/prestazione e wizard completati nel candidato integrato v0.4. Gate Windows 20261124-210244-e66ff89c: Engine1090, Rules6,citazioni7, zero failure/error/skip. Review finanziaria PASS sui quattro finding e review tecnica finale PASS sui quattro residui. Ultimo gate originale del parent in corso, evento11/11: nessuna chiusura o ulteriore review automatica senza verdetto. Il pro-rata non supportato resta null+gap, non viene approvato tramite fixture sintetiche.

### Esito finale ripresa 2026-11-24

V4.14 resta `blocked`, V4B attiva. Gate finale originale **NO-GO**: il pro-rata UE richiede un percorso numerico di produzione esatto e approvato per fonte/periodo/predicati; la fixture numerica sintetica non soddisfa il requisito. I finding di transizione sono corretti localmente in v0.5, non ancora approvato indipendentemente. Suite corrente: Engine1091,Rules6,citazioni7,tutti0failure/error/skip. Undici deleghe finite, nessun altro ciclo automatico. Prossima azione specifica e hash: [v4.14-integration-gate-result.md](roadmap/v4.14-integration-gate-result.md).

### Ripresa autonoma 2026-11-28

Selezione audit: V4.14, functional_since_audit=1, audit_due=false. Unico scope: percorso numerico UE source/period/predicate di produzione. Event14/18: continuazione authoring bounded 600s del tentativo interrotto, senza subdeleghe; candidato concreto con test e manifest prima della review normativa esatta (300s). Nessuna attivazione basata sulla proposta istituzionale non approvata. Conservare PASS transizioni v0.5, NO-GO parent e separazione pension_entitlement/scenario_projection. Suite sandbox non ripetuta per blocco Windows noto; runner esterno solo su codice cambiato. Stop su fonte/contratto insufficiente o gate pendente.

### Esito ripresa autonoma 2026-11-28

V4.14 `blocked`; evento14/18 concluso con diagnosi tecnica riproducibile, non un candidato approvato o un nuovo verdetto normativo.98 test/261 subtest mirati PASS,0failure/error/skip. Nel caso sintetico2026 il teorico ES resta2038.90 con IPC100/200: manca il contratto esatto source-bound per aggiornamento basi/confronto rami/ancoraggio e per i predicati numerici UE. Dettagli, hash e criterio di uscita in `roadmap/v4.14-integration-gate-result.md`, sezione evento14. Nessuna modifica runtime/Rules/Knowledge o attivazione, nessuna ripetizione della suite completa sandbox. Prossimo lavoro autorizzato: remediation di quel contratto/calcolo nello stesso V4.14, poi review indipendente esatta, integrazione e gate originale; nessun discendente selezionato. Il runner Windows non sostituisce l'approvazione normativa mancante. Budget usato14/18, non esaurito.

### Remediation eseguibile autorizzata 2026-11-28

Un solo ciclo sul residuo V4.14: fonti ufficiali -> nuova Knowledge/Rules -> kernel ES/UE candidato e integrazione pubblica -> golden/negativi -> manifest exact -> review normativa indipendente scoped -> review tecnica/gate originale -> suite Windows su candidato stabile. Event15/18 authoring1200s;event16/18 review600s;massimo18eventi totali. Il contratto mancante va preparato, non usato come stop prima del candidato. Nessuna riapertura dei PASS transitori o attivazione non approvata; il parent resta blocked fino ai gate effettivi.

### Ripresa dei finding e delle review interrotte

Nuova richiesta esplicita utente: una remediation bounded del candidato ES/UE e ripresa degli stessi due reviewer sul nuovo hash,600s ciascuno,default2eventi per questo ciclo. La fase precedente17/18eventi e le review PENDING per limiteuso sono conservate in `roadmap/v4.14-routing-history-through-event17.json`;nessun GO/NO-GO finale attribuito. Correggere LGSS209(2)-(5),applicabilita art50(2)2026/2359,receipt su originali+claims,wizard senza importo fittizio,provenance,dateINPS e validazione prepare. Il parent resta blocked;nessuna riapertura di gate passati o suite sandbox completa.

### Handoff storico: remediation concreta completata, gate parent allora aperto

V4.14 `blocked`. Candidato v0.3:LIMITED GO normativo scoped,15/15hashiniziali/finali;controlli tecnici v0.2PASS con delta di soli nome/hash pack dimostrato byte per byte. Mirati141test/294subtest,0failure/error/skip;274indici INE verificati. Teorico2075,67 e quota1923,79 distinti;nessuna data/diritto amministrativo inferito. Dettagli,limiti,hash e risultati in `roadmap/v4.14-integration-gate-result.md`. I gate già superati restano chiusi;v0.2NO-GOart50 resta storico e risolto nella nuova versione.

Prossima azione autorizzata: eseguire sul runner Windows esterno il comando sotto e fornire `planning/.runtime/test-gate/<run>/summary.json` con log,poi gate originale integrato V4.14. Il full1091storico non copre il codice cambiato. Nessun discendente o nuovo incremento funzionale selezionato.

```powershell
Set-Location 'D:\codeprojects\family-office-ai-project'
.\family-office-bootstrap\planning\run-v414-windows-gate.ps1 -RepoRoot (Get-Location).Path -FullSuite
```

### Checkpoint storico: gate originale V4.14 in verifica

Richiesta utente:verificare evidenze Windows e completare il gate integrato originale. Runner esterno20261128-134901-3b653088 verificato:preflightPASS,Engine1102/Rules6/citazioni7,0failure/error/skip;15/15hashv0.3stabili prima/dopo. Una sola review indipendente di riconciliazione dei6criteri originali,600s,sugli artefatti correnti e sui PASS esistenti;nessuna ricertificazione di fonti o gate gia passati. Stato parent resta blocked fino al verdetto. Manifest `roadmap/v4.14-original-parent-exit-manifest-20261128.json`,SHA256858022291aaa6c68ba817905060371748fb7c028a5b57f01bfb3bc36ffccd49a.

### Handoff corrente: V4.14 done, nessun successore autorizzato

Il gate originale indipendente e la suite completa corrente sono superati. Manifest finale `roadmap/v4.14-original-parent-exit-manifest-20261128.json`,SHA256858022291aaa6c68ba817905060371748fb7c028a5b57f01bfb3bc36ffccd49a;58/58hashstabili. Runner20261128-134901-3b653088:preflightPASS,Engine1102/Rules6/citazioni7,0failure/error/skip. Le approvazioni storiche restano nei rispettivi scope;la certezza individuale non e inferita da una proiezione.

Tutti i97incrementi V4B sono done. V5 e gia done per tutti i23item;V6 resta deferred e tutti i33item elencati sono done. Nessun incremento nuovo e selezionabile:V4B rimane in_progress soltanto come checkpoint operativo completato per l'invariante del selettore di una sola roadmap attiva. Serve una nuova voce o transizione esplicita con obiettivo e dipendenze,senza riaprire item completati.

Limiti conservati:percorso numerico ES/IT ordinario di dicembre2026 come scenario_projection,con prove INSS/INPS e fattori INE storici verificati;date e diritti amministrativi richiedono prova distinta. La scelta CANDIDATO e il messaggio legacy not_implemented nel plan senza input preparato conservano le etichette storiche;il comando guidato e il plan con input preparato raggiungono il rapporto integrato verificato.

### Verifica ripresa 2026-12-22

Audit roadmap OK: V4.14 done, audit_due=false. V4B 97/97 done, V5 23/23 done, V6 deferred con 33/33 done. Nessun successore autorizzato o predecessore incompleto da riprendere. Selezione terminata senza nuovi incrementi o deleghe. Resta necessaria una nuova voce o transizione esplicita con obiettivo e dipendenze.

## Nuova roadmap autorizzata — V4C, 2027-01-01

L'utente ha autorizzato una nuova estensione in tre incrementi consecutivi dopo il checkpoint V4B completato. V4C non riapre V4.14 e non cambia i verdetti storici.

## ID e titolo
V4.21a — Ricognizione fonti ufficiali e perimetro di simulazione

## Stato
`done`

### Esito e prossimo passo
Le fonti ufficiali attestano nuovi coefficienti INPS con decorrenza 2027-01-01 e nuovi scaglioni IRPEF nazionali per il solo 2027. Il rule pack teorico INPS in uso termina il 2026-12-31. Il servizio work-exit usa flussi pensionistici lordi e dichiara di non calcolare imposte o pensioni nette. La ricognizione e la sequenza dei tre incrementi sono in `roadmap/roadmap-v4c-retirement-readiness-2027.md`.

Prossimo incremento: V4.21b, Knowledge e Rules 2027, test sintetici e review normativa indipendente sul bundle esatto. I pack candidati non vanno attivati prima del gate.

Checkpoint V4.21b: candidati Knowledge/Rules preparati; 14 test mirati passano; citation index aggiornato senza nuovi gap relativi ai documenti 2027. Il gate normativo indipendente resta aperto. Manifest in `roadmap/v4.21b-review-manifest.md`; rigenerare l'hash del manifest dopo ogni correzione editoriale e prima di consegnarlo al reviewer.

Transizione roadmap: V4B è `done`; V4C è l'unica roadmap `in_progress`.
