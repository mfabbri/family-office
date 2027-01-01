# Roadmap Index and Selection Policy

Questo documento è il punto di ingresso unico per la pianificazione del progetto. Gli agenti devono usarlo insieme a `current-next-increment.md` per scegliere il prossimo micro-incremento senza richiedere una decisione manuale.

## Ordine delle roadmap

| Ordine | Roadmap | Obiettivo | Stato |
|---:|---|---|---|
| 0 | `roadmap-mvp.md` | Ingestion, patrimonio e simulazione iniziale | `done` |
| 1 | `roadmap-v1.md` | Parser documentali V1 | `done_with_gaps` |
| 2 | `roadmap-v2.md` | Cashflow, fiscalità, RITA e successione V1 | `done` |
| 3 | `roadmap-v3-decision-core.md` | Modello decisionale spiegabile | `done` |
| 4 | `roadmap-v4-wealth-planning.md` | Pianificazione patrimoniale multi-obiettivo | `done` |
| 5 | `roadmap-v4b-work-transition.md` | Transizione graduale dal lavoro e ponte pensionistico | `done` |
| 6 | `roadmap-v5-ai-orchestration.md` | Orchestrazione AI sopra strumenti deterministici | `done` |
| 7 | `roadmap-v6-operations-compliance.md` | Esercizio continuo, sicurezza e compliance | `deferred` |
| 8 | `roadmap-v4c-retirement-readiness-2027.md` | Aggiornamento normativo e preparazione della simulazione di uscita dal lavoro | `in_progress` |

Checkpoint finale2026-11-28: V4.14 e `done` dopo gate originale integrato GO e suite Windows corrente1102Engine/6Rules/7citazioni,tutti0failure/error/skip. Tutti i97incrementi V4B sono `done`;V4B rimane `in_progress` soltanto come checkpoint operativo completato,per mantenere l'invariante di una sola roadmap attiva. Non resta un incremento funzionale autorizzato da selezionare. V5 resta `done` con tutti i23item completati;V6 resta `deferred` con tutti i33item elencati gia completati. Non riaprire item done o inventare un successore:serve una nuova voce o transizione esplicita con obiettivo e dipendenze.

Storico:il recupero autorizzato2026-11-22 aveva riattivato V4B per V4.14,allora blocked. Il precedente handoff2026-11-21 e i completamenti indipendenti V4.15-V4.20 rimangono validi nel proprio scope scenario_projection. I NO-GO storici e le approvazioni limitate non vengono riscritti dalla chiusura attuale.

Nota di governance: `roadmap_audit.py` richiede esattamente una roadmap con stato `in_progress`. Quando tutti gli incrementi della roadmap attiva sono `done`, mantenere quella roadmap `in_progress` fino a quando la transizione successiva non apre formalmente la nuova roadmap attiva nello stesso aggiornamento.

Decisione di priorità 2026-10-11: sospendere temporaneamente nuovi incrementi V6 e riattivare V4B, richiesta per il journey automatico di uscita dal lavoro. La roadmap V6 mantiene gli stati dei suoi incrementi ma non è selezionabile finché V4B non completa il gate V4.20.

`done_with_gaps` indica che la capability è disponibile ma alcuni formati o fonti reali restano da aggiungere tramite incrementi mirati. Non blocca la roadmap successiva se i gap non sono prerequisiti dell'incremento selezionato.

## Stati ammessi per gli incrementi

- `planned`: definito e non iniziato;
- `in_progress`: incremento attivo riportato anche in `current-next-increment.md`;
- `done`: implementato, testato e documentato;
- `blocked`: non eseguibile finché non viene rimosso un impedimento esplicito;
- `deferred`: rinviato con motivazione registrata nel decision log.

Lo stato non deve essere dedotto dai commit o dal codice: deve essere scritto nella roadmap.

Ogni incremento deve inoltre dichiarare `**Tipo:**` con uno dei valori:

- `functional`: introduce o modifica una capability di prodotto e conta nella cadenza audit;
- `audit`: verifica periodica e azzera la cadenza quando passa a `done`;
- `governance`: modifica soltanto policy o automazioni di governo;
- `docs`: modifica soltanto documentazione o guide.

## Algoritmo di selezione

1. Leggere `family-office-engine/docs/current-next-increment.md`.
2. Eseguire `python family-office-engine/src/family_office_engine/governance/roadmap_audit.py` dalla root del progetto. Un errore blocca la selezione di un incremento funzionale.
3. Prima di scegliere un candidato, controllare in ordine **tutti** gli incrementi precedenti della roadmap attiva e la chiusura delle dipendenze dichiarate, non soltanto il blocco o il ramo candidato.
4. Se esiste un predecessore `planned`, `in_progress` o `blocked`, nessun incremento funzionale o audit successivo è eleggibile, salvo un percorso indipendente autorizzato da ADR esplicita e registrato nell'incremento corrente. L'eccezione corrente è limitata a V4.15, al relativo audit V4.15d e alla CLI V4.15e, che richiede entrambi completati, richiede che l'ADR sia presente e tutte le dipendenze esplicite siano `done`/`deferred`, e non rimuove gate per conclusioni giuridiche. Senza tali condizioni, riprendere il più antico predecessore incompleto; se è `blocked`, affrontare proprio quel blocco. Un GO limitato o la sola separabilità tecnica non autorizzano a saltare un gate.
5. Se `current-next-increment.md` punta a valle di un predecessore incompleto, non continuarlo: correggere prima il piano/planner e selezionare il lavoro che affronta il predecessore più antico.
6. Se contiene uno stato `planned` o `in_progress` e nessun gate precedente lo invalida, continuare quell'incremento.
7. Se lo stato è `blocked`, creare come incremento corrente il più piccolo lavoro necessario a rimuovere il blocco, oppure seguire un'eccezione ADR esplicita ammessa dal punto 4. Non saltare a una roadmap successiva.
8. Se l'incremento corrente è `done`, aprire la prima roadmap non completata nell'ordine della tabella, sempre applicando il gate dei predecessori.
9. Prima di selezionare il prossimo incremento funzionale, verificare la cadenza di code audit: dopo 4 incrementi funzionali completati senza audit, selezionare il micro-incremento di audit nella roadmap attiva. Il quarto incremento può essere marcato `done` e il validator deve riportare `audit_due=true`; da quel momento rifiuta un incremento funzionale successivo finché l'audit non è `done`, ma non blocca lavoro `docs` o `governance`. Se manca, crearlo con suffisso alfabetico senza rinumerare gli incrementi già tracciati. L'audit di cadenza non autorizza a saltare predecessori incompleti.
10. Selezionare il primo incremento con stato `planned` le cui dipendenze risultano `done` o `deferred` con motivazione compatibile e nessun predecessore incompleto.
11. Salvare il piano concreto in `current-next-increment.md` prima di modificare codice, regole, knowledge o workspace.
12. Al completamento, aggiornare nello stesso cambiamento:
   - stato dell'incremento nella roadmap;
   - `current-next-increment.md`;
   - test e contratti impattati;
   - `decision-log.md`.
13. Prima di chiudere, ripetere il controllo predecessori: ogni predecessore richiesto deve essere `done` oppure `deferred` con motivazione compatibile; un esito locale non cambia implicitamente lo stato del parent. Se il completamento chiude l'ultimo incremento della roadmap attiva, non lasciare l'indice senza roadmap `in_progress`: nello stesso aggiornamento mantenere temporaneamente la roadmap corrente attiva oppure aprire formalmente la roadmap successiva.

## Regola per i blocchi

Quando un incremento dipende da documenti personali mancanti, normativa non consolidata o un contratto non definito, l'agente deve creare un micro-incremento abilitante nella stessa roadmap. Esempi:

- fixture sintetica e contratto prima del parser reale;
- knowledge note e rule pack prima del calcolo fiscale;
- contratto e riconciliazione delle basi contributive prima della stima della pensione spagnola;
- migrazione dello snapshot prima dell'uso in una simulazione;
- data-quality check prima di una raccomandazione.

Un incremento abilitante deve essere aggiunto con suffisso alfabetico, ad esempio `V3.5a`, senza rinumerare gli incrementi già tracciati.

## Cadenza code audit

Ogni 4 incrementi funzionali completati deve essere eseguito un micro-incremento di code audit prima di procedere con il quinto incremento funzionale. Gli audit non contano nel gruppo dei 4.

L'audit usa `family-office-bootstrap/docs/code-audit-checklist.md` e deve almeno verificare:

- confini dei moduli e responsabilità;
- allineamento tra schema, builder, CLI, fixture, test e documentazione;
- copertura dei casi limite e regression suite;
- privacy e assenza di dati personali nei repository software;
- data gaps, error handling, dipendenze e duplicazioni;
- follow-up espliciti per debiti tecnici non corretti nello stesso audit.

## Gate tra roadmap

### Gate V2 → V3

- cashflow derivato dai documenti disponibile o gap esplicitamente bloccante;
- rule engine V1 versionato e invocabile;
- RITA e successione V1 producono output spiegabili, anche se parziali;
- snapshot con provenance e contratti stabili.

### Gate V3 → V4

- household graph, ownership, timeline e liquidità modellati;
- pension income e spese lifecycle integrati;
- carriera spagnola normalizzata da Vida Laboral e basi contributive; pensione spagnola stimata con regole versionate oppure bloccata esplicitamente per input insufficienti;
- coordinamento UE Italia–Spagna separa diritti nazionali, totalizzazione e quote pro-rata senza fondere i contributi;
- scenari, stress test e ranking multi-obiettivo riproducibili;
- ogni raccomandazione è riconducibile a facts, regole e simulazioni.

### Gate V4 → V5

- le principali decisioni patrimoniali sono esposte come tool deterministici;
- gli output includono fonti, ipotesi, limiti e confidence;
- esiste una suite di casi sintetici e golden scenarios;
- nessun calcolo fiscale o finanziario richiede un LLM.

### Gate V5 → V6

- router, planner ed executor AI usano esclusivamente tool registrati;
- le risposte citano evidenze e distinguono facts, assunzioni e raccomandazioni;
- esiste una evaluation suite contro hallucination, tool misuse e risposte non supportate.

## Requisiti trasversali

Questi requisiti valgono in tutte le roadmap e possono generare incrementi abilitanti anticipati:

- nessun dato personale nei repository software, rules o knowledge;
- niente LLM per calcoli fiscali, previdenziali o finanziari;
- provenance, versionamento e data gaps obbligatori;
- compatibilità multipiattaforma dei path;
- CLI semplice da usare: ogni capability utente deve preferire comandi corti con default del workspace, demo/smoke senza path JSON lunghi e help chiaro prima di richiedere opzioni avanzate;
- modifica manuale di file JSON vietata come percorso operativo normale: ogni capability utente deve offrire per default un import, wizard, generatore o comando `prepare` con default del workspace e salvataggio progressivo. Un JSON diretto e' ammesso solo se strettamente necessario per un contratto avanzato o integrazione esterna; l'incremento deve documentarne il motivo, offrire una guida/draft validabile localmente e non puo' rendere quel file l'unica strada per il flusso ordinario;
- UX question-first obbligatoria per le capability decisionali: il percorso utente parte da una domanda o decisione familiare, riusa e mostra i fatti disponibili, chiede solo dati mancanti e restituisce una risposta leggibile con assunzioni, `data_gaps`, limiti, provenienza e prossima azione. JSON, snapshot e sottocomandi di stato/validazione sono infrastruttura e non possono essere l'unico percorso documentato per ottenere un risultato;
- dipendenze Python esterne dichiarate in `family-office-engine/pyproject.toml`, installate nel venv del repository e verificate con l'interprete del venv prima di eseguire parser, CLI o test;
- output riproducibili con input e seed dichiarati;
- privacy conforme, titolarità trasparente verso autorità e intermediari;
- revisione umana per raccomandazioni fiscali, legali o di investimento.

## Regola di non anticipazione dell'AI

La roadmap V5 include inoltre, dopo V5.3 e prima di V5.4, il blocco deterministico V5.3a-V5.3h per `investment-opportunity/v1`, real estate a reddito, camper/rentable movable assets, financing/leverage, stress/opportunity cost e integrazione `wealth-strategy/v1`, con audit V5.3b e V5.3g per rispettare la cadenza di governance.

La roadmap V5 non può essere usata per colmare capacità deterministiche mancanti. L'AI può classificare, pianificare, recuperare conoscenza e spiegare output, ma non deve inventare dati, aliquote, rendimenti, diritti pensionistici o risultati di scenario.

## Regola integrativa di convergenza V4.14 (2026-11-14)

Per la roadmap V4B applicare `family-office-engine/docs/roadmap/v4.14-exit-contract.md` e `family-office-bootstrap/docs/playbooks/12-dual-gate-and-convergence.md`. Il controllo dei predecessori è invariato; il lavoro tecnico interno al predecessore bloccato può procedere se non amplia conclusioni normative, non dichiara `done` il parent e non seleziona discendenti. Distinguere l'esito software del consumer dalla validità di ciascuna conclusione giuridica. Un reviewer che non produce un verdetto su due tentativi equivalenti richiede una decisione mirata, non un loop. Il gate V4.20 non deve riaprire implicitamente V5.3, perché questa roadmap risulta già `done`; eventuali nuovi incrementi V5 devono essere motivati come nuova roadmap/estensione.


**Checkpoint storico, superato dal recupero del 2026-11-22:** handoff V4B completato il 2026-11-21 sul gate V4.20 `20261121-220726-8d7ef9ad`. V5 e riattivata come roadmap attiva secondo il criterio V4.20; V5.3 resta `done` e funge da checkpoint perche tutti gli incrementi V5 elencati sono gia completati. V6 resta `deferred`; i suoi incrementi elencati risultano gia `done`. Non esiste al momento un incremento funzionale `planned` selezionabile.

## Recupero V4.14 - 2026-11-22

La nuova autorizzazione utente riattiva V4B per il residuo pensionistico. Il checkpoint V5.3 e la precedente assenza di lavoro selezionabile sono storici. V4.14 resta blocked fino al proprio gate integrato; il piano operativo e la matrice dei finding sono in `v4.14-recovery-plan.md`. Non riaprire gli incrementi completati o trasferire GO tra versioni.
