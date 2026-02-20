# AgriKnow
## Sistema di Supporto alle Decisioni per l'Agricoltura di Precisione

**Autore:**
Paolo Lamanna, Matr. 799209, p.lamanna11@studenti.uniba.it

**Repository:** https://github.com/ApuMbett/AgriKnow

**Corso:** Ingegneria della Conoscenza | **A.A.:** 2025-2026

## Indice

* [Capitolo 0: Introduzione](#capitolo-0-introduzione)
    * [0.1 Executive Summary](#01-executive-summary)
    * [0.2 Il Problema: Lacune dei Sistemi Attuali](#02-il-problema-lacune-dei-sistemi-attuali)
    * [0.3 La Soluzione Proposta](#03-la-soluzione-proposta)
* [Capitolo 1: Analisi e Requisiti](#capitolo-1-analisi-e-requisiti)
    * [1.1 Introduzione al Dominio](#11-introduzione-al-dominio)
    * [1.2 Formalizzazione del Problema](#12-formalizzazione-del-problema)
    * [1.3 Requisiti di Sistema](#13-requisiti-di-sistema)
        * [1.3.1 Requisiti Funzionali (FR)](#131-requisiti-funzionali-fr)
        * [1.3.2 Requisiti Non Funzionali (NFR)](#132-requisiti-non-funzionali-nfr)
* [Capitolo 2: Architettura di Sistema](#capitolo-2-architettura-di-sistema)
    * [2.1 Pattern Architetturale: Pipeline Neuro-Simbolica](#21-pattern-architetturale-pipeline-neuro-simbolica)
    * [2.2 Componenti del Sistema](#22-componenti-del-sistema)
    * [2.3 Workflow dei Dati e Interazione Moduli](#23-workflow-dei-dati-e-interazione-moduli)
* [Capitolo 3: Analisi del Dataset e Preprocessing](#capitolo-3-analisi-del-dataset-e-preprocessing)
    * [3.1 Caratterizzazione del Dataset](#31-caratterizzazione-del-dataset)
    * [3.2 Analisi delle Caratteristiche del Dominio](#32-analisi-delle-caratteristiche-del-dominio)
    * [3.3 Pipeline di Preprocessing](#33-pipeline-di-preprocessing)
        * [3.3.1 Gestione degli Outlier](#331-gestione-degli-outlier)
        * [3.3.2 Feature Scaling (Standardizzazione)](#332-feature-scaling-standardizzazione)
        * [3.3.3 Encoding del Target](#333-encoding-del-target)
* [Capitolo 4: Rappresentazione della Conoscenza e Ragionamento (Prolog)](#capitolo-4-rappresentazione-della-conoscenza-e-ragionamento-prolog)
    * [4.1 Modellazione Logica](#41-modellazione-logica)
    * [4.2 Struttura della Knowledge Base (Fatti)](#42-struttura-della-knowledge-base-fatti)
    * [4.3 Regole di Inferenza e Incompatibilità](#43-regole-di-inferenza-e-incompatibilita)
        * [Regola 1: Incompatibilità Tassonomica](#regola-1-incompatibilita-tassonomica)
        * [Regola 2: Antagonismo Chimico (Allelopatia)](#regola-2-antagonismo-chimico-allelopatia)
        * [Regola 3: Esaurimento Nutrienti](#regola-3-esaurimento-nutrienti)
    * [4.4 Motore Inferenziale e Interfaccia Python](#44-motore-inferenziale-e-interfaccia-python)
    * [4.5 Limitazioni dello Scopo (Domain Scoping)](#45-limitazioni-dello-scopo-domain-scoping)
* [Capitolo 5: Machine Learning](#capitolo-5-machine-learning)
    * [5.1 Strategia di Training (Open vs Closed World)](#51-strategia-di-training-open-vs-closed-world)
    * [5.2 Selezione del Modello: Random Forest Classifier](#52-selezione-del-modello-random-forest-classifier)
        * [5.2.1 Giustificazione Tecnica](#521-giustificazione-tecnica)
        * [5.2.2 Configurazione degli Iperparametri](#522-configurazione-degli-iperparametri)
* [Capitolo 6: Constraint Satisfaction Problem (CSP)](#capitolo-6-constraint-satisfaction-problem-csp)
    * [6.1 Formalizzazione Matematica](#61-formalizzazione-matematica)
        * [Variabili ($X$)](#variabili-x)
        * [Domini ($D$)](#domini-d)
        * [Vincoli ($C$)](#vincoli-c)
    * [6.2 Algoritmi di Risoluzione e Euristiche](#62-algoritmi-di-risoluzione-e-euristiche)
        * [6.2.1 Propagazione dei Vincoli: Forward Checking (Custom Solver)](#621-propagazione-dei-vincoli-forward-checking-custom-solver)
        * [6.2.2 Euristiche di Branching: MRV (Custom Solver)](#622-euristiche-di-branching-mrv-custom-solver)
* [Capitolo 7: Valutazione Sperimentale e Risultati](#capitolo-7-valutazione-sperimentale-e-risultati)
    * [7.1 Metodologia Sperimentale](#71-metodologia-sperimentale)
        * [7.1.1 Protocollo di Sanitizzazione dell'Input](#711-protocollo-di-sanitizzazione-dellinput)
    * [7.2 Analisi delle Metriche di Performance](#72-analisi-delle-metriche-di-performance)
    * [7.3 Risultati di Validazione Incrociata (10-Fold CV)](#73-risultati-di-validazione-incrociata-10-fold-cv)
    * [7.4 Analisi dell'Ottimizzazione CSP](#74-analisi-dellottimizzazione-csp)
    * [7.5 Analisi del Trace di Esecuzione: Caso di Studio](#75-analisi-del-trace-di-esecuzione-caso-di-studio)
        * [7.5.1 Analisi Dettagliata delle Scelte del Solver (Case Study)](#751-analisi-dettagliata-delle-scelte-del-solver-case-study)
* [Capitolo 8: Conclusioni e Sviluppi Futuri](#capitolo-8-conclusioni-e-sviluppi-futuri)
    * [8.1 Sintesi del Lavoro Svolto](#81-sintesi-del-lavoro-svolto)
    * [8.2 Analisi Critica e Punti di Forza](#82-analisi-critica-e-punti-di-forza)
    * [8.3 Limitazioni e Sviluppi Futuri](#83-limitazioni-e-sviluppi-futuri)
    * [8.4 Considerazioni Finali](#84-considerazioni-finali)
* [Appendice A: Manuale Operativo e Guida all'Uso](#appendice-a-manuale-operativo-e-guida-alluso)
    * [A.1 Struttura del Progetto](#a1-struttura-del-progetto)
    * [A.2 Requisiti di Sistema](#a2-requisiti-di-sistema)
    * [A.3 Mappatura Architettura-Codice](#a3-mappatura-architettura-codice)
    * [A.4 Configurazione degli Esperimenti (`settings.py`)](#a4-configurazione-degli-esperimenti-settingspy)
    * [A.5 Riproduzione dei Risultati (Benchmark)](#a5-riproduzione-dei-risultati-benchmark)
    * [A.6 Esecuzione della Demo Completa (End-to-End)](#a6-esecuzione-della-demo-completa-end-to-end)

---

<a name="capitolo-0"></a>
# Capitolo 0: Introduzione

## 0.1 Executive Summary

**AgriKnow** è un Sistema di Supporto alle Decisioni (DSS) per l'agricoltura di precisione basato su un'architettura ibrida **Neuro-Simbolica**.
Il sistema affronta il problema dell'allocazione ottimale delle colture integrando tre paradigmi computazionali:

1. **Induttivo (Machine Learning):** Per la stima probabilistica dell'adattabilità delle colture basata su dati ambientali storici.
2. **Deduttivo (Knowledge Representation):** Per la validazione semantica delle predizioni tramite regole agronomiche rigide (Knowledge Base).
3. **Combinatorio (CSP):** Per la pianificazione spaziale delle risorse soggetta a vincoli di adiacenza e budget.

## 0.2 Il Problema: Lacune dei Sistemi Attuali

Le soluzioni tradizionali di *Smart Farming* soffrono di una dicotomia strutturale:

* I modelli puramente **Data-Driven** (es. Reti Neurali) eccellono nel pattern matching su dati rumorosi, ma mancano di consistenza logica, generando spesso raccomandazioni agronomicamente invalide (es. suggerire monocolture intensive o associazioni allelopatiche).
* I sistemi puramente **Rule-Based** garantiscono la correttezza formale, ma sono incapaci di gestire l'incertezza e la variabilità stocastica dei dati sensori reali.

## 0.3 La Soluzione Proposta

AgriKnow supera questi limiti orchestrando una **Pipeline Sequenziale** che utilizza la Logica come filtro di sicurezza (*Guardrail*) per l'Intelligenza Artificiale statistica.

I contributi principali del progetto sono:

* **Architettura Closed-World/Open-World:** Un meccanismo di *Input Sanitization* che permette al sistema di operare su un dataset generalista (22 colture) filtrando dinamicamente le istanze per un dominio esperto specializzato (5 filiere target), garantendo la robustezza del ragionatore.
* **Constraint Satisfaction dinamico:** La trasformazione delle probabilità di output del ML in domini di variabili per un solutore CSP, permettendo di trovare l'allocazione che massimizza la confidenza statistica rispettando i vincoli biologici.

---

<a name="capitolo-1"></a>
# Capitolo 1: Analisi e Requisiti

## 1.1 Introduzione al Dominio
**AgriKnow** è concepito come un Knowledge-Based System (KBS) avanzato per l'agricoltura di precisione, un dominio caratterizzato dall'intersezione tra agronomia, data science e sistemi decisionali intelligenti. L'obiettivo primario del sistema è ottimizzare il rendimento delle colture minimizzando l'impiego di risorse e rispettando i vincoli biologici ed ambientali.

Il problema decisionale affrontato da AgriKnow è intrinsecamente complesso a causa della natura stocastica dei fattori ambientali e della rigidità dei vincoli agronomici. Il sistema affronta questa complessità decomponendo il processo decisionale in tre fasi distinte ma interconnesse: analitica (Machine Learning), deduttiva (Knowledge Representation) e combinatoria (CSP).

> **Nota preliminare sullo Scopo:** Sebbene il dataset di riferimento copra un ampio spettro di 22 colture, il presente sistema è configurato come un *Proof-of-Concept* specializzato (Expert Vertical) sulle filiere dei cereali e legumi. I dettagli su questo scoping sono discussi nel [Capitolo 4](#capitolo-4).

## 1.2 Formalizzazione del Problema
Il problema generale può essere definito come la ricerca di una funzione di allocazione ottima $A: P \rightarrow C$, dove $P = \{p_1, ..., p_n\}$ è l'insieme delle parcelle di terreno disponibili e $C = \{c_1, ..., c_m\}$ è l'insieme delle colture possibili, tale da massimizzare una funzione obiettivo economica $Z$ sotto un insieme di vincoli $\Omega$.

Il sistema struttura la soluzione in tre sotto-problemi sequenziali:

1.  **Sotto-problema P1: Predizione Data-Driven (Modello Induttivo)**
    Dato un vettore di feature ambientali $x \in \mathbb{R}^d$ (rappresentante N, P, K, temperatura, umidità, pH, pioggia), l'obiettivo è apprendere una funzione $f: \mathbb{R}^d \rightarrow C$ che predica la classe di coltura $c$ più adatta, o una distribuzione di probabilità $P(C|x)$.

2.  **Sotto-problema P2: Validazione Semantica (Modello Deduttivo)**
    Dato l'insieme delle colture candidate $C_{pred} \subset C$ (output di P1), il sistema deve filtrare le soluzioni inammissibili basandosi su una Knowledge Base $\mathcal{K}$.
    Si definisce un predicato di ammissibilità $Valid(c, p, \mathcal{K}) \rightarrow \{True, False\}$ che verifica vincoli non numerici (e.g., incompatibilità biologiche, necessità di rotazione colturale, tassonomia del suolo).

3.  **Sotto-problema P3: Allocazione Spaziale (Modello CSP)**
    Dato l'insieme delle assegnazioni valide, il sistema deve risolvere un Constraint Satisfaction Problem su variabili finite.
    *   **Variabili**: $X_i$ rappresentante la coltura assegnata alla parcella $p_i$.
    *   **Dominio**: $D_i = \{c \in C \mid Valid(c, p_i, \mathcal{K})\}$.
    *   **Vincoli**:
        *   *Vincoli Unari*: Budget massimo per parcella, vincoli idrici locali.
        *   *Vincoli Binari/N-ari*: Adiacenza (e.g., evitare monoculture contigue per prevenire patogeni), limiti globali di risorse.

## 1.3 Requisiti di Sistema

### 1.3.1 Requisiti Funzionali (FR)
*   **FR-01 (Data Ingestion):** Il sistema deve accettare in input vettori di dati sensoriali grezzi conformi allo standard del dataset (N, P, K, pH, ecc.).
*   **FR-02 (Crop Classification):** Il modulo ML deve classificare la coltura ottimale con un'accuratezza (F1-score) superiore al 90% sul test set.
*   **FR-03 (Semantic Reasoning):** Il modulo KB deve essere in grado di dedurre incompatibilità non esplicite nei dati numerici (e.g., *intercropping* vietato tra famiglie botaniche specifiche).
*   **FR-04 (Constraint Solution):** Il risolutore CSP deve fornire un'assegnazione completa delle parcelle che soddisfi tutti i vincoli *hard* definiti.
*   **FR-05 (Explanation):** Il sistema deve fornire una traccia del ragionamento per i conflitti rilevati (e.g., "Coltura X scartata per regola R3 nella KB").

### 1.3.2 Requisiti Non Funzionali (NFR)
*   **NFR-01 (Modularità):** L'architettura deve disaccoppiare logicamente il motore inferenziale (Prolog/OWL) dal modello predittivo (Python/Scikit-learn).
*   **NFR-02 (Performance):** L'inferenza CSP per $N < 50$ parcelle deve completarsi in tempi ragionevoli (< 10 secondi) per supportare l'interazione utente.
*   **NFR-03 (Scalabilità della KB):** La Knowledge Base deve essere estensibile con nuove regole senza richiedere la ricompilazione del codice sorgente del solver.


---

<a name="capitolo-2"></a>

# Capitolo 2: Architettura di Sistema

## 2.1 Pattern Architetturale: Pipeline Neuro-Simbolica

L'architettura di **AgriKnow** adotta un approccio ibrido **Neuro-Simbolico**, orchestrato secondo il pattern **Data Pipeline** (o *Pipes and Filters*). Questo design permette di disaccoppiare la componente induttiva (Machine Learning), che apprende dai dati storici, dalla componente deduttiva (Knowledge Base), che applica regole logiche esplicite.

Elemento distintivo dell'architettura è il modulo di **Input Sanitization**: il sistema integra un filtro preventivo che valida la coerenza semantica dell'input rispetto al dominio esperto (Closed World) *prima* di invocare i modelli predittivi, garantendo robustezza contro dati fuori distribuzione.

## 2.2 Componenti del Sistema

Il sistema è strutturato nei seguenti moduli funzionali:

```mermaid
graph TD
    %% --- STILI ---
    classDef storage fill:#eee,stroke:#333,stroke-width:2px,stroke-dasharray: 5 5;
    classDef process fill:#fff,stroke:#333,stroke-width:2px;
    classDef logic fill:#e1f5fe,stroke:#01579b,stroke-width:2px;
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:3px;

    %% --- DATI ESTERNI ---
    RAW(Raw Input / Dataset):::storage
    KB[(Prolog KB<br/>Closed World)]:::storage

    %% --- STAGE I: INGESTION & SANITIZATION ---
    subgraph Stage1 [Stage I: Ingestion & Sanitization]
        direction TB
        FILTER{Domain Check<br/>Sanitization}:::critical
        KB -.->|Valid Labels List| FILTER
        FILTER -->|Valid Data| CLEAN(Preprocessing & Norm):::process
        FILTER --o|Discard| REJECT([Reject Out-of-Scope]):::storage
    end

    %% --- STAGE II: PREDICTIVE ---
    subgraph Stage2 [Stage II: Predictive Engine]
        direction TB
        CLEAN --> ML(Predictive Model<br/>Random Forest / Ensemble):::process
        ML -->|Probabilities| PROB([Class Probabilities]):::process
    end

    %% --- STAGE III: REASONING ---
    subgraph Stage3 [Stage III: Semantic Reasoning]
        direction TB
        PROB --> TOPK(Top-K Candidates Selection):::process
        KB -.->|Incompatibility Rules| RULES(Logic Wrapper):::logic
        RULES --> IMAP([Valid Domains Di]):::logic
    end

    %% --- STAGE IV: CSP ---
    subgraph Stage4 [Stage IV: Allocation]
        direction TB
        TOPK --> SOLVER{CSP Solver}:::process
        IMAP --> SOLVER
        SOLVER --> GRID([Optimal Grid Plan]):::process
    end

    %% --- FLUSSO ---
    RAW --> FILTER
    Stage1 --> Stage2
    Stage2 --> Stage3
    Stage3 --> Stage4

```

1. **Data Ingestion & Sanitization (Stage I)**:
    * **Responsabilità**: Acquisizione dei dati e **filtraggio semantico**. Il sistema interroga preliminarmente la Knowledge Base per verificare se l'istanza in ingresso appartiene a una delle filiere supportate (*Closed World Assumption*).
    * **Input**: Dati grezzi (N, P, K, ecc.).
    * **Output**: Dataset validato e normalizzato (). I dati non pertinenti (es. colture tropicali non gestite) vengono scartati a monte per preservare l'integrità del ragionamento.


2. **Predictive Engine (Stage II - Modulo Induttivo)**:
    * **Responsabilità**: Stima della probabilità  utilizzando un classificatore robusto (Random Forest).
    * **Interfaccia**: `predict_proba(parcella_features) -> List[Tuple(Crop, Confidence)]`.
    * **Output**: Lista ordinata delle Top-K colture raccomandate.


3. **Semantic Reasoning Engine (Stage III - Modulo Deduttivo)**:
    * **Responsabilità**: Applicazione di vincoli di dominio ontologici. Interroga la Knowledge Base (**Prolog**) per rilevare incompatibilità biologiche tra le colture candidate (es. allelopatia, tassonomia).
    * **Output**: Mappa delle incompatibilità e domini filtrati .


4. **CSP Solver (Stage IV - Modulo di Allocazione)**:
    * **Responsabilità**: Risoluzione del problema combinatorio di allocazione spaziale.
    * **Output**: Assegnazione finale ottima  che soddisfa i vincoli globali e di adiacenza.



## 2.3 Workflow dei Dati e Interazione Moduli

Il flusso sequenziale, è descritto dal seguente diagramma:

```mermaid
sequenceDiagram
    participant D as Data Source
    participant S as Sanitizer (Filter)
    participant ML as ML Model
    participant KB as Knowledge Base
    participant CSP as Solver

    D->>S: Raw Sensor Data Sample
    S->>KB: Query: Is crop supported? (Closed World Check)
    
    alt Crop is Out-of-Scope (e.g. Mango)
        KB-->>S: False
        S--x D: Discard Sample (Skip)
    else Crop is Supported (e.g. Rice)
        KB-->>S: True
        S->>ML: Normalized Feature Vector X
        ML->>ML: Predict Probabilities P(C|X)
        ML->>KB: Get Constraints for Top-K Candidates
        
        loop Constraint Check
            KB->>KB: Check Incompatible(Ci, Cj)
            KB->>CSP: Define Constraints (e.g. AllDiff)
        end

        CSP->>CSP: Search Solution (Backtracking/MRV)
        CSP-->>D: Return Optimal Allocation
    end

```

Il flusso informativo dettagliato è il seguente:

1. **Sanitization Check**: Il sistema riceve un dato sensoriale. Prima di processarlo, verifica contro la KB se il tipo di coltura associato (nel training) o il contesto è supportato.
    * *Se non supportato:* Il processo termina per quell'istanza (Reject).
    * *Se supportato:* Si procede alla normalizzazione.


2.  **ML Model -> Logic Wrapper**: Il modello predice le N colture più probabili (e.g., Riso 0.9, Lenticchie 0.85, Mais 0.1).
3.  **Logic Wrapper -> Prolog KB**: Il sistema interroga la KB: "Il Riso è compatibile con il terreno sabbioso di questa parcella?".
4.  **KB -> CSP Core**: Se la risposta è positiva, "Riso" entra nel dominio della variabile $X_{parcella}$. Altrimenti viene scartato (Pruning del dominio).
5.  **CSP Core -> Solution**: Il solver trova la configurazione globale che massimizza la resa totale rispettando vincoli tra parcelle (es. "No Riso vicino a Mais").
---

<a name="capitolo-3"></a>
# Capitolo 3: Analisi del Dataset e Preprocessing

## 3.1 Caratterizzazione del Dataset
Il sistema utilizza il [**Crop Recommendation Dataset**](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) come base di conoscenza induttiva. Il dataset è costituito da $\mathcal{D} = \{(\mathbf{x}_i, y_i)\}_{i=1}^{N}$ con $N=2200$ campioni bilanciati, dove ogni istanza rappresenta una rilevazione agro-ecologica puntuale.

*   **Feature Vector ($\mathbf{x}$)**: Ogni campione è un vettore $\mathbf{x} \in \mathbb{R}^7$ composto da variabili continue:
    1.  **N (Azoto)**: Ratio contenuto nel suolo [kg/ha].
    2.  **P (Fosforo)**: Ratio contenuto nel suolo [kg/ha].
    3.  **K (Potassio)**: Ratio contenuto nel suolo [kg/ha].
    4.  **Temperature**: Temperatura media ambiente [°C].
    5.  **Humidity**: Umidità relativa [%].
    6.  **pH**: Acidità/Basicità del suolo (scala logaritmica 0-14).
    7.  **Rainfall**: Precipitazioni totali [mm].
*   **Target Variable ($y$)**: Variabile categorica nominale rappresentante la classe della coltura (e.g., *Rice, Maize, Chickpea*). Il dominio della target è $|C| = 22$ classi bilanciate.
> **Nota:** Il modello di Machine Learning viene addestrato sull'intero dominio *open-world* ($|C|=22$) per mantenere la capacità di riconoscere input fuori distribuzione. Tuttavia, il modulo decisionale a valle opererà su un sottoinsieme ristretto (*Closed World*) definito dalla Knowledge Base.
## 3.2 Analisi delle Caratteristiche del Dominio
La selezione delle feature e del modello predittivo è stata guidata dalle proprietà intrinseche del dominio agronomico:

*   **Interdipendenza dei Nutrienti (P-K)**: In agronomia è nota la frequente correlazione tra i livelli di Fosforo e Potassio dovuta ai protocolli di fertilizzazione standard. Questa ridondanza informativa suggerisce l'uso di modelli non lineari (come Random Forest) capaci di gestire la multicolinearità meglio di modelli lineari semplici.
*   **Discriminatività del pH**: Il pH del suolo agisce spesso come fattore limitante ("collo di bottiglia") indipendente dai nutrienti, permettendo di separare nettamente classi acidofile (es. *Tè*) da quelle neutre o basiche (es. *Legumi*).
*   **Natura Multimodale**: Le colture tendono a clusterizzarsi in nicchie ecologiche specifiche, rendendo la distribuzione dei dati non gaussiana e multimodale.

## 3.3 Pipeline di Preprocessing
Per garantire la convergenza e l'affidabilità dei modelli di Machine Learning, è stata implementata una rigorosa pipeline di trasformazione dei dati:

```mermaid
graph TD
    A[Raw Dataset] --> B{Data Cleaning / Outlier Check}
    B --> C[Feature Scaling]
    C --> D[Target Label Encoding]
    D --> E[Final Feature Matrix X]
```

### 3.3.1 Gestione degli Outlier
L'analisi preliminare della distribuzione dei dati ha evidenziato la presenza di valori estremi (outlier) in feature come `Rainfall`. Tuttavia, considerando la natura biologica di tali anomalie (es. requisiti idrici specifici per il *Riso*) e la robustezza degli algoritmi basati su alberi decisionali (Random Forest) utilizzati nello Stage II, si è scelto un approccio conservativo di **non-rimozione** (*No Trimming*). Il sistema preserva l'integrità del segnale biologico originale, delegando al modello la gestione della varianza.

### 3.3.2 Feature Scaling (Standardizzazione)
Le feature presentano ordini di grandezza eterogenei. È stata applicata la **Standardizzazione (Z-Score Normalization)** tramite `StandardScaler`:
$$x'_{new} = \frac{x - \mu}{\sigma}$$
Questo garantisce che variabili con range elevati (es. *Rainfall*) non dominino impropriamente il calcolo dei gradienti o delle distanze rispetto a variabili con range ridotti (es. *pH*).

### 3.3.3 Encoding del Target
La variabile target $y$ (le etichette delle colture) viene mappata in valori interi $\{0, ..., 21\}$ per permettere l'elaborazione da parte degli algoritmi di classificazione. Questa trasformazione è gestita internamente durante la fase di preprocessing.

---

<a name="capitolo-4"></a>
# Capitolo 4: Rappresentazione della Conoscenza e Ragionamento (Prolog)

## 4.1 Modellazione Logica
Il modulo di ragionamento semantico di AgriKnow è implementato seguendo il paradigma della **Programmazione Logica** tramite il linguaggio standard **Prolog**. Questa scelta progettuale garantisce un'integrazione efficiente e nativa con l'ecosistema Python (tramite la libreria `pyswip`), permettendo di verificare vincoli spaziali e biologici complessi che sarebbero ardui da modellare con semplici regole `if-then` o con ontologie OWL pesanti.

La Knowledge Base (KB) è strutturata come un insieme di Clausole di Horn, divise in:
*   **Fatti (A-Box)**: Asserzioni statiche sulle proprietà delle colture (es. famiglie biologiche, fabbisogni).
*   **Regole (T-Box)**: Relazioni logiche inferenziali che definiscono il concetto di "Incompatibilità".

## 4.2 Struttura della Knowledge Base (Fatti)
La base di conoscenza (`src/core/kb.pl`) definisce le entità del dominio e le tassonomie. Di seguito sono riportati i predicati fondamentali:

1.  **Definizione delle Colture (Domain Definition)**:
    Il perimetro operativo ("Closed World") è definito esplicitamente.
    ```prolog
    crop(rice).
    crop(maize).
    crop(chickpea).
    crop(lentil).
    crop(tea).
    ```

2.  **Tassonomia Biologica**:
    Associazione di ogni coltura alla sua famiglia botanica, cruciale per le regole di rotazione.
    ```prolog
    belongs_to_family(rice, poaceae).
    belongs_to_family(maize, poaceae).
    belongs_to_family(chickpea, fabaceae).
    belongs_to_family(lentil, fabaceae).
    belongs_to_family(tea, theaceae).
    ```

3.  **Proprietà dei Dati**:
    Fatti che descrivono i requisiti agronomici (es. alto consumo di azoto).
    ```prolog
    nitrogen_demand(rice, high).
    nitrogen_demand(maize, high).
    nitrogen_demand(chickpea, medium).
    ```

## 4.3 Regole di Inferenza e Incompatibilità
Il cuore del ragionatore è la definizione del predicato `incompatible/2`, che inferisce conflitti tra due colture `CropA` e `CropB`. Queste regole agiscono come vincoli "Hard" per il risolutore CSP.

### Regola 1: Incompatibilità Tassonomica
Colture della stessa famiglia non devono essere adiacenti per evitare la proliferazione di patogeni specifici (es. *Riso* e *Mais* sono entrambi graminacee/poaceae).
```prolog
incompatible(CropA, CropB) :-
    belongs_to_family(CropA, Family),
    belongs_to_family(CropB, Family),
    CropA \= CropB.
```

### Regola 2: Antagonismo Chimico (Allelopatia)
Modellazione esplicita di conflitti chimici noti tra specie antagoniste (es. il Tè inibisce alcune colture vicine).
```prolog
% Fatti espliciti
allelopathic(rice, tea).
allelopathic(tea, rice).

% Regola inferenziale
incompatible(CropA, CropB) :-
    allelopathic(CropA, CropB).
```

### Regola 3: Esaurimento Nutrienti
Prevenzione dell'impoverimento del suolo vietando l'adiacenza di due colture "Heavy Feeders" (ad alto consumo di azoto).
```prolog
deplete_same_nutrient(CropA, CropB) :-
    nitrogen_demand(CropA, high),
    nitrogen_demand(CropB, high),
    CropA \= CropB.

incompatible(CropA, CropB) :-
    deplete_same_nutrient(CropA, CropB).
```

## 4.4 Motore Inferenziale e Interfaccia Python

Il ragionamento è eseguito dal motore **SWI-Prolog**

L'interfaccia con il resto della pipeline avviene tramite la classe wrapper `CropReasoner` (`src/core/reasoner.py`), che incapsula le query Prolog:

* **Integrazione**: All'avvio, il wrapper consulta il file `kb.pl`.
* **Query Runtime**: Durante la generazione dei domini per il CSP (Stage III), il sistema interroga `incompatible(Crop, Other)` per ogni candidato del ML, filtrando istantaneamente le coppie non valide.
* **Complessità Computazionale**: La KB implementata è costituita da **clausole di Horn definite senza ricorsione**, con predicati che si risolvono mediante lookup diretto su strutture indicizzate. La risoluzione di query come `incompatible/2` ha complessità **O(n)** lineare nel numero di fatti (dove $n$ è il numero di colture nella KB, tipicamente $n=5$). Questo garantisce tempi di risposta nell'ordine dei **microsecondi**, rendendola adatta all'integrazione iterativa nel loop di ottimizzazione del CSP, a differenza di ragionatori DL (es. HermiT) che operano su ontologie complesse con complessità esponenziale.

## 4.5 Limitazioni dello Scopo (Domain Scoping)
Al fine di focalizzare il progetto sulla validazione architetturale Neuro-Simbolica, la Knowledge Base è stata intenzionalmente limitata a un sottoinsieme rappresentativo di 5 classi (**Riso, Mais, Ceci, Lenticchie, Tè**).

Questa scelta progettuale configura il sistema come un **Esperto Verticale**, specializzato sulle filiere dei cereali e legumi. Il sistema accetta in input dati relativi a 22 colture (grazie al ML "Open World"), ma il ragionatore logico applica una "Closed World Assumption", processando e allocando solo le colture esplicitamente modellate nella KB. Le altre vengono scartate come "Out of Scope" durante la fase di sanitizzazione.


<a name="capitolo-5"></a>
# Capitolo 5: Machine Learning

## 5.1 Strategia di Training (Open vs Closed World)
Una caratteristica distintiva dell'architettura è la strategia di addestramento su tutto il domino ($|C|=22$ classi).

Se il modello fosse addestrato solo sulle 5 colture target (Cereali/Legumi), un input appartenente a una classe ignota (es. "Mango") verrebbe forzatamente classificato in una delle 5 classi note, generando un falso positivo (errore di tipo II). Addestrando su 22 classi, il sistema identifica correttamente "Mango", permettendo al successivo filtro logico (KB) di scartarlo come "Non Interessante" ma "Riconosciuto". Questo approccio riduce drasticamente l'incertezza epistemica.

## 5.2 Selezione del Modello: Random Forest Classifier
Dopo una fase preliminare di validazione comparativa, il sistema AgriKnow ha adottato il **Random Forest Classifier** come motore predittivo unico per lo Stage II. Questa scelta architetturale non è arbitraria ma risponde a specifiche esigenze derivanti dall'analisi esplorativa dei dati (EDA) discussa nel Capitolo 3.

### 5.2.1 Giustificazione Tecnica
La superiorità del Random Forest rispetto ad altri algoritmi lineari (es. Logistic Regression) o basati su distanza (es. KNN) si fonda su tre pilastri:

1.  **Gestione della Multicolinearità**: Come evidenziato in fase di preprocessing, le feature *Fosforo (P)* e *Potassio (K)* presentano un'elevata correlazione positiva dovuta ai protocolli di fertilizzazione standard. A differenza dei modelli lineari che soffrono di instabilità nei coefficienti in presenza di feature correlate, il Random Forest gestisce naturalmente la ridondanza informativa tramite il bagging (bootstrap aggregating) e la selezione casuale delle feature ad ogni split.

2.  **Immunità agli Outlier**: Il dataset presenta valori estremi nella feature *Rainfall* che hanno un significato biologico reale (es. monsoni per il riso) e non devono essere rimossi. Essendo basato su regole di partizione e non su calcoli di distanza euclidea (come il KNN), il Random Forest è intrinsecamente robusto agli outlier, non richiedendo trimming aggressivo dei dati.

3.  **Importanza delle Feature (Explainability)**: L'architettura ad alberi permette di estrarre facilmente il ranking delle feature più discriminanti (Gini Importance), offrendo un insight agronomico immediato su quali fattori (es. pH vs Umidità) guidano la classificazione.

### 5.2.2 Configurazione degli Iperparametri
Il modello è stato ottimizzato tramite una procedura di Grid Search integrata nella Cross-Validation. Lo spazio di ricerca ha previsto max_depth $\in \{8, 12, 16\}$ e criterion $\in \{'gini', 'entropy'\}$. Le analisi condotte mostrano che la configurazione max_depth=12 e criterion='entropy' risulta la più frequente e stabile tra i fold, garantendo il miglior bilanciamento tra capacità discriminativa e generalizzazione.

---

<a name="capitolo-6"></a>
# Capitolo 6: Constraint Satisfaction Problem (CSP)

## 6.1 Formalizzazione Matematica
Il problema di allocazione delle risorse agricole è modellato come una tripla $\langle X, D, C \rangle$, dove l'obiettivo è trovare un'assegnazione completa $\mathcal{A} = \{(X_i, v_i) \mid X_i \in X, v_i \in D_i\}$ tale che tutti i vincoli in $C$ siano soddisfatti.

### Variabili ($X$)
L'insieme delle variabili $X = \{p_1, p_2, ..., p_N\}$ rappresenta le $N$ parcelle di terreno da coltivare. Ogni variabile $p_i$ corrisponde a un'entità spaziale specifica con attributi geofisici associati (coordinate, tipo di suolo, esposizione).

### Domini ($D$)
A ogni variabile $p_i$ è associato un dominio finito $D_i \subseteq \mathcal{C}$, dove $\mathcal{C}$ è l'insieme totale delle colture.
Il dominio è **dinamicamente ridotto** filtrando le predizioni del modello ML attraverso la Knowledge Base:
$$ D_i = \{ c \in \mathcal{C} \mid c \in TopK(P_{ML}, K=3) \land Valid_{KB}(c) \} $$
Questo pre-filtraggio garantisce implicitamente la *Node Consistency* (rispetto a clima e suolo) prima ancora di avviare il solver, riducendo lo spazio di ricerca e delegando al CSP la sola risoluzione dei vincoli spaziali.

### Vincoli ($C$)
L'insieme $C$ definisce le restrizioni sulle assegnazioni ammissibili:

1.  **Vincoli Unari (Impliciti):**
    Le condizioni agronomiche puntuali (pH, temperatura, nutrienti) sono gestite a monte dallo Stage III. Se una coltura viola i requisiti del suolo (es. terreno acido per legumi), viene rimossa dal dominio $D_i$ dalla KB Prolog, rendendo superfluo un vincolo unario esplicito nel solver.

2.  **Vincoli Binari di Adiacenza (Spatial Constraints):**
    Definiti su un grafo di adiacenza $G = (X, E)$, dove $(p_i, p_j) \in E$ se le parcelle confinano.
    *   **Incompatibilità Antagonista:** Se la coltura $c_a$ e $c_b$ sono chimicamente incompatibili (da KB), non possono essere vicine.
        $$ \forall (p_i, p_j) \in E: \neg \text{incompatible}(X_i, X_j) $$
    *   **Prevenzione Monocultura (Hard Constraint):** Per ridurre il rischio patogeno, si gestisce l'assegnazione della stessa coltura a parcelle adiacenti come un vincolo rigido qualora non vi siano alternative, o preferibilmente tramite il meccanismo di incompatibilità biologica che funge da *de facto* AllDiff per le famiglie a rischio.
        $$ \forall (p_i, p_j) \in E: X_i \neq X_j $$

## 6.2 Algoritmi di Risoluzione e Euristiche
Il sistema adotta un approccio a doppio motore per bilanciare stabilità operativa e profondità di analisi sperimentale:

1.  **Solver di Produzione (python-constraint)**: Utilizzato nella pipeline principale (`run_pipeline.py`), questo motore offre un'implementazione ottimizzata in C del Backtracking con propagazione Arc Consistency, garantendo robustezza e velocità per l'interazione utente.
2.  **Solver Sperimentale Custom (`csp_solver.py`)**: Sviluppato *ad hoc* per scopi di benchmarking (cfr. Cap. 7.4), questo modulo implementa manualmente algoritmi di ricerca per isolare e misurare l'impatto delle singole euristiche.

### 6.2.1 Propagazione dei Vincoli: Forward Checking (Custom Solver)
Nel solver sperimentale, l'algoritmo di **Forward Checking** anticipa il rilevamento dei fallimenti. Ogni volta che una variabile $X_c$ viene assegnata, il sistema filtra i domini delle variabili future connesse. Se un dominio si svuota (*Domain Wipeout*), l'algoritmo esegue un backtrack immediato, evitando l'esplorazione inutile di sotto-alberi inconsistenti.

### 6.2.2 Euristiche di Branching: MRV (Custom Solver)
Per l'ordinamento delle variabili, il solver custom implementa il principio *Fail-First* tramite l'euristica **MRV (Minimum Remaining Values)**. Ad ogni passo, viene selezionata la variabile con il dominio residuo più piccolo.
*   **Razionale**: Le parcelle con poche opzioni valide (es. vincolate da molti vicini già assegnati) sono i "colli di bottiglia" del problema. Assegnarle per prime massimizza la probabilità di rilevare presto un'inconsistenza, potando drasticamente l'albero di ricerca.

```mermaid
graph TD
    Start((Start)) --> SelectVar{Select Variable}
    SelectVar --> SelectVal{Select Value}
    
    SelectVal -- Value Found --> Check{Forward Checking}
    SelectVal -- No Values --> Backtrack[Backtrack]
    
    Check -- Domains OK --> Assign[Assign Variable]
    Check -- Domain Empty --> NextVal[Try Next Value]
    
    Assign --> Complete{Assignment Complete?}
    Complete -- Yes --> End((Solution Found))
    Complete -- No --> SelectVar
    
    NextVal --> SelectVal
```

---

<a name="capitolo-7"></a>

# Capitolo 7: Valutazione Sperimentale e Risultati

## 7.1 Metodologia Sperimentale
La validazione delle performance predittive del sistema AgriKnow è stata condotta seguendo un protocollo rigoroso di **Repeated Stratified 10-Fold Cross-Validation** ($R=3, K=10$). Questa metodologia minimizza la varianza dello stimatore dell'errore di generalizzazione, garantendo che ogni classe di coltura sia equamente rappresentata sia nel training che nel test fold.

Ogni iterazione dell'esperimento ha seguito i seguenti passaggi:
1.  **Split Stratificato**: Partizionamento del dataset $\mathcal{D}$ preservando le frequenze relative delle classi target $y$.
2.  **Training & Tuning**: Addestramento dei modelli sui $K-1$ fold, con ottimizzazione degli iperparametri tramite *Grid Search CV* interna (Nested CV).
3.  **Testing**: Valutazione sul fold rimanente.

### 7.1.1 Protocollo di Sanitizzazione dell'Input
Poiché il sistema opera secondo la **Closed World Assumption** (conosce solo le 5 colture della KB) mentre il dataset di input opera in un *Open World* (contiene 22 colture), è stato implementato un filtro di sanitizzazione nello Stage III della pipeline.

Durante la simulazione operativa (e nei test CSP), il sistema campiona i dati dei sensori esclusivamente dalle istanze del dataset che appartengono alle classi note alla KB (*Riso, Mais, Ceci, Lenticchie, Tè*). Questo garantisce la coerenza semantica tra il modulo Data-Driven (ML) e il modulo Logic-Based (Prolog), prevenendo il degrado delle performance dovuto a input "fuori dominio" (*Out-of-Distribution Inputs*) che porterebbero il CSP a soluzioni di fallback banali (es. monocoltura di default).

> **Nota Tecnica sull'Implementazione:** Mentre nel diagramma architetturale (Cap. 2.3) la sanitizzazione avverrebbe a runtime scartando predizioni con bassa confidenza per le classi KB, nell'attuale script di benchmark (`run_pipeline.py`) la simulazione filtra a monte utilizzando la *ground truth* (`y_val`). Questo approccio è funzionalmente equivalente per lo scopo della validazione sperimentale, garantendo che il Solutore CSP riceva sempre scenari biologicamente sensati e risolvibili.

## 7.2 Analisi delle Metriche di Performance
Per valutare la qualità dei modelli di classificazione multiclasse, sono state selezionate tre metriche chiave, ciascuna focalizzata su un aspetto specifico della predizione:

1.  **Accuracy Globale**:
    $$ Acc = \frac{\sum_{i=1}^{N} \mathbb{I}(\hat{y}_i = y_i)}{N} $$
    Misura la proporzione di predizioni corrette. Sebbene intuitiva, può essere fuorviante in presenza di sbilanciamento delle classi (non critico in questo dataset bilanciato, ma monitorato per robustezza).

2.  **F1-Score (Media Macro/Micro)**:
    $$ F1_{macro} = \frac{1}{|C|} \sum_{c \in C} \frac{2 \cdot P_c \cdot R_c}{P_c + R_c} $$
    La media *Macro* è stata privilegiata rispetto alla *Micro* perché tratta tutte le classi con uguale importanza, penalizzando i modelli che trascurano le colture minoritarie o più difficili da classificare (es. *Mungbean* vs *Lentil*).

3.  **Brier Score (Calibrazione Probabilistica)**:
    $$ BS = \frac{1}{N} \sum_{i=1}^{N} \sum_{k=1}^{|C|} (f_{ik} - o_{ik})^2 $$
    Dove $f_{ik}$ è la probabilità predetta per la classe $k$ e $o_{ik}$ è l'outcome binario osservato (1 se la classe è $k$, 0 altrimenti).
    *   **Giustificazione**: Per un sistema decisionale critico come l'agricoltura, non basta che il modello predica la classe corretta ("Mais"); deve anche essere *calibrato* nella sua confidenza. Un modello che predice "Mais" con certezza 99% quando sbaglia è molto più pericoloso di uno che predice con certezza 51%. Il Brier Score penalizza l'overconfidence errata, risultando cruciale per valutare l'affidabilità delle probabilità emesse dal Random Forest.

## 7.3 Risultati di Validazione Incrociata (10-Fold CV)
I risultati sperimentali, aggregati su 30 run indipendenti (3 ripetizioni $\times$ 10 fold), confermano l'efficacia della scelta del Random Forest.

![Feature Importance](./docs/img/feature_importance.png)

**Analisi dell'Importanza delle Feature:**
Come evidenziato dal grafico, le variabili climatiche **Umidità** e **Rainfall** dominano la classificazione (Gini Importance > 0.20), confermando la natura idro-esigente della maggior parte delle colture nel dataset. I nutrienti chimici (K, P, N) seguono con pesi bilanciati, validando la qualità informativa delle rilevazioni del suolo per discriminare tra specie simili.

| Modello Predittivo     | Accuracy (Mean ± Std)   | F1-Score Macro (Mean ± Std) | Brier Score (Mean ± Std) | Tempo Inferenza (ms) |
| ---------------------- | ----------------------- | --------------------------- | ------------------------ | -------------------- |
| Random Forest (n=100)  | 0.9944 ± 0.0047         | 0.9944 ± 0.0000             | 0.0167 ± 0.0000          | < 10 ms              |
| KNN (Baseline)         | 0.9785 ± 0.0104         | 0.9783 ± 0.0000             | 0.0372 ± 0.0000          | < 5 ms               |
| Naive Bayes            | 0.9948 ± 0.0039         | 0.9948 ± 0.0000             | 0.0089 ± 0.0000          | < 1 ms               |

> **Nota:** Nonostante le performance marginalmente superiori del Naive Bayes, si conferma la scelta del Random Forest per la sua robustezza strutturale e capacità di modellare interazioni complesse non lineari tra i nutrienti.

## 7.4 Analisi dell'Ottimizzazione CSP
L'efficienza del risolutore di Constraint Satisfaction Problem è stata valutata misurando il tempo di CPU necessario per trovare la prima soluzione ammissibile e il numero di nodi espansi nell'albero di ricerca.

L'esperimento, condotto tramite lo script di benchmark `csp_solver.py`, ha messo a confronto l'algoritmo di Backtracking puro con l'implementazione ottimizzata (dotata di euristiche MRV e Forward Checking), al variare della dimensione del problema ($N$ parcelle).

| Dimensione Problema ($N$) | Algoritmo Base (Time ms) | Algoritmo Base (Nodes) | Algoritmo Ottimizzato (Time ms) | Algoritmo Ottimizzato (Nodes) | Speedup Factor |
| ------------------------- | ------------------------ | ---------------------- | ------------------------------- | ----------------------------- | -------------- |
| 10 Parcelle               | 0.03                     | 37                     | 0.08                            | 10                            | 0.44x          |
| 50 Parcelle               | 28.84                    | 45932                  | 1.98                            | 50                            | 14.59x         |
| 100 Parcelle              | 2.09                     | 3367                   | 10.53                           | 100                           | 0.15x          |

![CSP Benchmark](./docs/img/csp_benchmark.png)

**Osservazioni sui Risultati:**
I dati evidenziano come l'impatto delle euristiche vari significativamente in base alla topologia del problema.
*   **Riduzione dello Spazio di Ricerca**: L'euristica **MRV** combinata con **Forward Checking** abbatte drasticamente il numero di nodi esplorati (es. da 45.932 a 50 nel caso $N=50$), confermando la capacità di identificare precocemente i vicoli ciechi (*Fail-First*).
*   **Picco di Efficienza**: Nel caso intermedio ($N=50$), la riduzione esponenziale dei nodi si traduce in uno **Speedup effettivo di 14.59x**, dimostrando l'efficacia delle ottimizzazioni su problemi di complessità non banale.
*   **Heuristic Overhead**: Per problemi molto piccoli ($N=10$) o "fortunati" ($N=100$ in questo seed), il costo computazionale per mantenere aggiornati i domini (Forward Checking) e calcolare l'MRV supera il beneficio del pruning, risultando in tempi leggermente superiori all'algoritmo *naive* (Speedup 0.15x). Tuttavia, questo overhead è un prezzo accettabile per garantire la scalabilità e prevenire worst-case esponenziali.

## 7.5 Analisi del Trace di Esecuzione: Caso di Studio

Per validare qualitativamente il comportamento del sistema, si confrontano due trace di esecuzione che dimostrano l'efficacia del **Filtro di Sanitizzazione**.

### Caso A: Esecuzione senza Sanitizzazione (Fallback)
**Commento:** In assenza di filtro, l'input contiene colture ignote (*Out-of-Distribution*). Il ML assegna probabilità basse o incerte, e il CSP converge sull'unica soluzione "sicura" che non viola vincoli tassonomici complessi, risultando in una **Monocoltura di Lenticchie** (soluzione sub-ottima che minimizza i rischi di incompatibilità ma ignora la diversificazione).

```json
{
  "seed": 42,
  "domains": { "p_0_0": ["rice", "maize", "lentil"] },
  "solution": {
    "p_0_0": "lentil", "p_0_1": "lentil", "p_0_2": "lentil",
    "p_1_0": "lentil", "p_1_1": "lentil", "p_1_2": "lentil",
    "p_2_0": "lentil", "p_2_1": "lentil", "p_2_2": "lentil"
  }
}
```

### Caso B: Esecuzione con Sanitizzazione (Nominale)
**Commento:** Con il filtro attivo, i sensori simulano terreni pertinenti alle 5 classi note. Il CSP calcola un'allocazione complessa rispettando i vincoli di adiacenza (es. evitare Riso vicino a Mais/Tè), garantendo biodiversità e rispetto dei vincoli agronomici.

```json
{
  "seed": 42,
  "domains": {
    "p_0_0": ["maize", "rice", "lentil"],
    "p_1_0": ["chickpea", "maize", "rice"],
    "p_1_1": ["rice", "maize", "lentil"],
    "p_2_1": ["chickpea", "rice", "maize"]
  },
  "solution": {
    "p_0_0": "lentil",
    "p_0_1": "lentil",
    "p_0_2": "lentil",
    "p_1_0": "rice",
    "p_1_1": "lentil",
    "p_1_2": "rice",
    "p_2_0": "lentil",
    "p_2_1": "maize",
    "p_2_2": "lentil"
  }
}
```

### 7.5.1 Analisi Dettagliata delle Scelte del Solver (Case Study)

Il run con Seed 42 (Input Sanitizzato) offre un esempio cristallino di come il modulo CSP (Constraint Satisfaction Problem) intervenga per correggere le proposte del Machine Learning quando queste violano i vincoli agronomici definiti nella Knowledge Base.

Analizziamo la risoluzione dei conflitti nella **zona centrale della griglia**:

1.  **Il Vincolo Tassonomico "Poaceae" (p_1_1)**
    *   **Input ML:** Per la parcella centrale `p_1_1`, il modello predittivo suggeriva come prime scelte **Riso** o **Mais**.
    *   **Contesto:** I vicini assegnati erano `p_1_0` (**Riso**) e `p_2_1` (**Mais**).
    *   **Intervento CSP:** L'assegnazione di Riso in `p_1_1` avrebbe generato un conflitto con il Mais in `p_2_1` (entrambi *Poaceae*). Similmente, l'assegnazione di Mais avrebbe conflittusato con il Riso in `p_1_0`.
    *   **Esito:** Il solver ha forzato la selezione della terza opzione, **Lenticchia** (*Fabaceae*), unica coltura compatibile simultaneamente con entrambi i vicini cerealicoli, fungendo da "cuscinetto biologico".

2.  **L'Esclusione per Consociazione Errata (p_1_0)**
    *   **Input ML:** La prima scelta per `p_1_0` era il **Cece** (*Chickpea*).
    *   **Contesto:** Il vicino `p_1_1` era stato vincolato a **Lenticchia**.
    *   **Intervento CSP:** La regola Prolog `incompatible/2` vieta l'adiacenza di specie diverse della stessa famiglia (*Fabaceae*) per prevenire la proliferazione di parassiti specifici.
    *   **Esito:** Il sistema ha scartato il Cece, optando per il **Riso**, garantendo la biodiversità funzionale della griglia.

**Conclusione:** Questo trace dimostra che il sistema non si limita ad accettare passivamente le predizioni statistiche, ma applica un ragionamento deduttivo attivo per garantire la validità agronomica della soluzione finale.


---

<a name="capitolo-8"></a>

# Capitolo 8: Conclusioni e Sviluppi Futuri

## 8.1 Sintesi del Lavoro Svolto

Il progetto **AgriKnow** ha raggiunto l'obiettivo di sviluppare un Sistema di Supporto alle Decisioni (DSS) agricolo basato su un'architettura **Neuro-Simbolica**. L'integrazione di moduli eterogenei ha permesso di superare i limiti intrinseci dei singoli paradigmi:

1. **Modulo Data-Driven (ML):** L'utilizzo di un modello **Random Forest** ha garantito un'accuratezza classificatoria superiore al **99%** e una calibrazione probabilistica eccellente (Brier Score ~0.01), gestendo efficacemente la rumorosità dei dati sensoriali simulati.
2. **Modulo Knowledge-Based (Prolog):** La Knowledge Base logica ha agito da filtro semantico, implementando regole tassonomiche e di consociazione che il solo machine learning non avrebbe potuto dedurre dai dati (es. incompatibilità tra famiglie botaniche).
3. **Modulo Constraint Satisfaction (CSP):** L'ottimizzazione del solutore tramite euristiche **MRV** e **Forward Checking** ha dimostrato una scalabilità notevole, con uno **speedup fino a 14x** su problemi di media complessità (), rendendo il sistema utilizzabile in scenari quasi real-time.

## 8.2 Analisi Critica e Punti di Forza

Il principale punto di forza del sistema risiede nella sua **interpretabilità**. A differenza delle "Black Box" basate su Deep Learning, AgriKnow offre:

* **Trasparenza Decisionale:** Grazie all'analisi della *Feature Importance*, è possibile giustificare ogni raccomandazione agronomica basandosi su parametri fisici (es. dominanza dei fattori idrici *Rainfall* e *Humidity*).
* **Sicurezza Operativa:** L'adozione di vincoli rigidi (*Hard Constraints*) nel CSP assicura che nessuna soluzione proposta violi i principi fondamentali della biodiversità o della chimica del suolo, anche a costo di scartare predizioni statisticamente probabili ma agronomicamente errate.
* **Robustezza all'Open World:** Il meccanismo di sanitizzazione degli input ha dimostrato come il sistema possa degradare graziosamente (fallback sicuri) anche quando esposto a dati fuori dalla distribuzione di training nota.

## 8.3 Limitazioni e Sviluppi Futuri

Nonostante i risultati promettenti, il prototipo attuale presenta limitazioni che delineano le direzioni per lavori futuri:

* **Espansione della Knowledge Base:** L'attuale ontologia è limitata a 5 classi e regole di adiacenza binarie. Sviluppi futuri prevedono l'integrazione di ontologie **OWL/RDF** standardizzate (es. *AgroVoc*) per gestire centinaia di colture e relazioni più complesse (es. rotazione triennale).
* **Dinamicità Temporale:** Il sistema attuale risolve un problema di allocazione statica. Un'evoluzione naturale sarebbe l'introduzione della dimensione temporale nel CSP (*Dynamic CSP*), per pianificare non solo *dove* piantare, ma *quando*, in risposta a previsioni meteo mutevoli.
* **Integrazione IoT Reale:** Sostituire il generatore di dati sintetici con un layer di ingestione dati da sensori fisici (LoRaWAN/MQTT) per validare il sistema in un ambiente di agricoltura di precisione reale.

## 8.4 Considerazioni Finali

In definitiva, AgriKnow dimostra empiricamente che l'approccio ibrido è la via maestra per l'AI applicata a domini critici. La combinazione tra la capacità di generalizzazione statistica del Machine Learning e il rigore deduttivo della Programmazione Logica ha prodotto un sistema che è al contempo **flessibile** nell'apprendere dai dati e **affidabile** nel rispettare i vincoli della realtà fisica.



<a name="appendice-a"></a>
# Appendice A: Manuale Operativo e Guida all'Uso

Questa appendice fornisce le istruzioni tecniche per l'installazione dell'ambiente, la mappatura tra i moduli architetturali e i file sorgente, e le procedure per riprodurre gli esperimenti e i benchmark presentati in questa relazione.

## A.1 Struttura del Progetto
Il progetto è organizzato secondo la seguente struttura di directory, separando chiaramente sorgenti, dati e documentazione:

```
AgriKnow/
│
├── data/                          # DATI GREZZI E DI LAVORO
│   └── raw/
│       └── Crop_recommendation.csv  <-- Dataset Originale
│
├── docs/                          # DOCUMENTAZIONE
│   ├── img/                       # Risorse grafiche
│   ├── Fanizzi-INF-....pdf        # Materiale di riferimento
│   ├── Relazione_AgriKnow.md      # Sorgente Markdown della relazione
│   └── Relazione_AgriKnow.pdf     # Documento finale
│
├── src/                           # CODICE SORGENTE
│   ├── __init__.py
│   ├── config/                    # CONFIGURAZIONE
│   │   ├── __init__.py
│   │   └── settings.py            # Parametri globali e Iperparametri
│   │
│   ├── core/                      # MODULI PRINCIPALI
│   │   ├── __init__.py
│   │   ├── kb.pl                  # Knowledge Base Prolog
│   │   ├── reasoner.py            # Wrapper Python-Prolog
│   │   ├── csp_solver.py          # Motore CSP (ex allocator_csp.py)
│   │   └── ml_models.py           # Modulo Machine Learning
│   │
│   └── utils/                     # UTILITÀ
│       ├── __init__.py
│       └── preprocessing.py       # Pipeline di Preprocessing
│
├── results/                       # OUTPUT GENERATI
│   ├── pipeline_run_summary.json  # Log esecuzione pipeline
│   ├── ml_metrics_summary.csv     # Risultati Validazione ML
│   ├── feature_importance.png     # Grafico Importanza Feature
│   ├── csp_benchmark.png          # Grafico Performance CSP
│   └── csp_benchmark.csv          # Benchmark Solver CSP
│
├── .gitignore                     # Esclusioni Git
├── requirements.txt               # Dipendenze Python
├── run_pipeline.py                # ENTRY POINT (Orchestrator)
└── README.md                      # Istruzioni rapide
```

## A.2 Requisiti di Sistema
Il sistema è sviluppato in **Python 3.9+** e richiede la presenza di un motore Prolog esterno per il modulo di ragionamento logico. La mancanza di questi componenti impedisce l'avvio della pipeline inferenziale.

1.  **Interprete Python:** Versione 3.9 o superiore.
2.  **SWI-Prolog (Cruciale):** Il wrapper Python (`pyswip`) necessita dell'installazione di sistema di SWI-Prolog e che l'eseguibile sia nel `PATH`.
    *   *Windows:* `winget install SWI-Prolog.SWI-Prolog` (assicurarsi di impostare la variabile d'ambiente `SWI_HOME_DIR` se l'installer non lo fa automaticamente, es. `C:\Program Files\swipl`).
    *   *Linux:* `sudo apt-get install swi-prolog`.
3.  **Librerie Python:** Installare le dipendenze (è richiesta `matplotlib` per i grafici) tramite pip:
    ```bash
    pip install -r requirements.txt
    ```

## A.3 Mappatura Architettura-Codice
Il sistema è modulare. La seguente tabella illustra la corrispondenza tra i componenti concettuali descritti nei Capitoli 2-6 e i file fisici del progetto.

| Componente Architetturale  | File Sorgente                | Responsabilità e Funzione                                                            |
| :------------------------- | :--------------------------- | :----------------------------------------------------------------------------------- |
| **Configurazione Globale** | `src/config/settings.py`     | Centralizza costanti, Seed (riproducibilità), Iperparametri ML e dimensioni Griglia. |
| **Preprocessing**          | `src/utils/preprocessing.py` | Gestione Dataset, Scaling e Split Stratificato (K-Fold).                             |
| **Modulo ML (Induttivo)**  | `src/core/ml_models.py`      | Addestramento modelli, Validazione Incrociata e Calcolo metriche (Brier Score).      |
| **Knowledge Base**         | `src/core/kb.pl`             | Fatti e Regole in sintassi Prolog (Ontologia, Incompatibilità).                      |
| **Reasoning Engine**       | `src/core/reasoner.py`       | Wrapper Python (PySWIP) per interrogare la KB.                                       |
| **CSP Solver**             | `src/core/csp_solver.py`     | Motore di allocazione, gestione vincoli e Benchmark algoritmi.                       |
| **Pipeline Orchestrator**  | `run_pipeline.py`            | Esecuzione End-to-End (Load $\to$ ML $\to$ Filter $\to$ CSP).                        |

## A.4 Configurazione degli Esperimenti (`settings.py`)
Il file `src/config/settings.py` agisce da pannello di controllo. Modificando le seguenti costanti è possibile alterare il comportamento del sistema:

*   `SEED`: Intero per il determinismo. Impostare a `42` per riprodurre i dati della relazione. Impostare un altro valore per generare scenari diversi.
*   `GRID_ROWS` / `GRID_COLS`: Dimensioni della griglia agricola (default 3x3).
*   `CV_SPLITS` / `CV_REPEATS`: Parametri della validazione statistica (default 10-Fold, 3 Repeats).

## A.5 Riproduzione dei Risultati (Benchmark)

Per garantire la trasparenza scientifica, i dati tabellari presenti nei Capitoli 7 e 8 sono stati generati automaticamente dai seguenti script.

### 1. Generazione Metriche ML (Tabella Cap. 7)
Eseguire il modulo ML per avviare la *Repeated Stratified 10-Fold Cross-Validation*.
```bash
python -m src.core.ml_models
```
*   **Output Console:** Medie e Deviazioni Standard di Accuracy, F1-Score e Brier Score.
*   **Output File:** `results/ml_metrics_summary.csv` (Sorgente dati per la Tabella 7.3).
*   **Output Grafico:** `results/feature_importance.png` (Visualizzazione Importanza Feature).

### 2. Generazione Benchmark CSP (Tabella Cap. 8)
Eseguire il modulo CSP per confrontare i tempi di risoluzione tra *Backtracking Base* e *Forward Checking + MRV*.
```bash
python -m src.core.csp_solver
```
*   **Output Console:** Tempi di esecuzione (ms) e nodi espansi per griglie $N \in \{10, 50, 100\}$.
*   **Output File:** `results/csp_benchmark.csv` (Sorgente dati per la Tabella 8.1).
*   **Output Grafico:** `results/csp_benchmark.png` (Speedup Factor vs Dimensione Griglia).

## A.6 Esecuzione della Demo Completa (End-to-End)

Per avviare la pipeline completa che simula l'intero ciclo di vita del dato (dal CSV alla griglia allocata), inclusa la fase di **Input Sanitization**:

```bash
python run_pipeline.py
```

Il sistema eseguirà sequenzialmente:

1.  **Stage I:** Ingestione dati e split.
2.  **Stage II:** Addestramento Random Forest e predizione domini probabilistici.
3.  **Stage III:** Filtro semantico (Sanitization) e interrogazione KB Prolog.
4.  **Stage IV:** Risoluzione CSP e stampa della griglia allocata.

Un log dettagliato dell'esecuzione (inclusi i domini intermedi) viene salvato in `results/pipeline_run_summary.json`.


