# Vehicle Maintenance Workshop

Modulo Odoo 19 per la gestione operativa di officine di manutenzione veicoli: anagrafiche, interventi, ricambi, costi, fatturazione e autorizzazioni utente.

> **Nota sullo sviluppo:** gran parte del modulo è stata progettata e realizzata da me. Commenti, documentazione e ottimizzazioni, ove indicate, sono stati prodotti con un approccio di vibecoding, utilizzando strumenti di intelligenza artificiale come supporto alla scrittura e alla revisione del codice.

## Indice

- [Funzionalità](#funzionalità)
- [Architettura del modulo](#architettura-del-modulo)
- [Ruoli e sicurezza](#ruoli-e-sicurezza)
- [Requisiti](#requisiti)
- [Installazione con Docker](#installazione-con-docker)
- [Utilizzo](#utilizzo)
- [Struttura del repository](#struttura-del-repository)
- [Stato dello sviluppo](#stato-dello-sviluppo)
- [Roadmap](#roadmap)

## Funzionalità

### Gestione veicoli

- Anagrafica con targa, marca, modello, anno di immatricolazione e proprietario.
- Registrazione dei chilometri attuali.
- Gestione della data dell'ultima revisione e calcolo automatico della revisione successiva.
- Vincolo univoco sulla targa.
- Contatori degli interventi e delle fatture associate.
- Collegamenti rapidi agli interventi e alle fatture del veicolo.

### Gestione degli interventi

- Riferimento progressivo generato automaticamente dalla sequenza Odoo `INT`.
- Associazione a veicolo, cliente e una o più tipologie di intervento.
- Workflow con stati: **Bozza → Confermato → In corso → Completato → Fatturato / Cancellato**.
- Gestione delle ore lavorate.
- Inserimento dei ricambi utilizzati, quantità, prezzo, costo e totale riga.
- Calcolo automatico del costo totale dell'intervento.
- Ricerca dei ricambi preconfigurati per una tipologia di intervento.

### Ricambi e disponibilità

- Estensione del modello `product.product` con quantità totale e quantità disponibile.
- Quantità utilizzate registrate nelle righe di intervento.
- Calcolo della quantità residua per prodotto.
- Vincolo che impedisce di utilizzare una quantità superiore a quella disponibile.
- Vincolo sulla non negatività delle quantità.

### Fatturazione

- Creazione di una fattura cliente a partire da un intervento completato.
- Generazione delle righe per ricambi utilizzati e ore lavorate.
- Utilizzo del prodotto configurato con nome `Ore Lavoro` come voce di manodopera.
- Collegamento diretto tra fattura e intervento tramite il campo `workorder_id`.
- Apertura della fattura associata direttamente dalla scheda dell'intervento.

### Sicurezza

- Gruppi distinti per meccanico, capo officina e amministrazione.
- Permessi differenziati per veicoli, interventi, ricambi e configurazioni.
- Regola di accesso che limita al responsabile della propria attività gli interventi visibili ai meccanici.

## Architettura del modulo

Il modulo estende i modelli standard di Odoo per la contabilità, i prodotti e i contatti.

| Modello | Descrizione |
|---|---|
| `vehicle.vehicle` | Anagrafica dei veicoli, revisione e contatori |
| `vehicle.workorder` | Intervento, stato, ricambi, ore e fatturazione |
| `vehicle.workorder.ricambio` | Riga di ricambio associata a un intervento |
| `vehicle.workorder.type` | Tipologia standardizzata di intervento |
| `vehicle.workorder.type.product` | Prodotti e quantità consigliati per una tipologia |
| `product.product` | Estensione con quantità totale e residua |
| `account.move` | Estensione con collegamento all'intervento |

Relazioni principali:

```text
res.partner ──┬── proprietario del veicolo
              └── cliente dell'intervento

vehicle.vehicle
       │
       └── vehicle.workorder
              ├── vehicle.workorder.type
              ├── vehicle.workorder.ricambio ── product.product
              ├── ore lavorate
              └── account.move
```

## Ruoli e sicurezza

| Ruolo | Accesso principale |
|---|---|
| Meccanico | Veicoli, interventi propri, ricambi e tipologie |
| Capo officina | Gestione completa dell'officina e configurazioni |
| Amministrazione | Lettura dei veicoli e degli interventi, fatturazione e contabilità |

I ruoli sono definiti in `security/security.xml`; i permessi CRUD sono configurati in `security/ir.model.access.csv`.

## Requisiti

- Docker
- Docker Compose
- Odoo 19
- PostgreSQL 15

Le dipendenze dichiarate dal modulo sono `base`, `product` e `account`.

## Installazione con Docker

1. Clona il repository:

   ```bash
   git clone https://github.com/tommasosollo/Odoo-Manutenzione-Veicoli.git
   cd Odoo-Manutenzione-Veicoli
   ```

2. Avvia i servizi:

   ```bash
   docker compose up -d
   ```

3. Apri Odoo all'indirizzo:

   ```text
   http://localhost:8069
   ```

4. Crea un database e abilita la modalità sviluppatore.

5. Apri **Applicazioni**, aggiorna l'elenco delle applicazioni e installa **Vehicle Maintenance Workshop**.

Il modulo viene montato in `/mnt/extra-addons/vehicle_maintenance_workshop`; i dati PostgreSQL sono conservati nel volume Docker `db-data`.

> Per uso locale, è possibile utilizzare la password amministratore configurata in `config/odoo.conf`. Prima di pubblicare o distribuire il progetto, sostituirla con una credenziale segreta.

## Utilizzo

1. Registra un veicolo con targa, proprietario e chilometraggio.
2. Crea una tipologia di intervento e associa i prodotti predefiniti.
3. Crea un intervento, seleziona il veicolo e il cliente.
4. Inserisci le tipologie richieste, gli eventuali ricambi e le ore lavorate.
5. Segui gli stati fino a **Completato**.
6. Usa l'azione **Fattura** per generare la fattura cliente.
7. Apri la fattura dalla scheda dell'intervento o dagli elenchi di fatturazione.

Il prodotto `Ore Lavoro` deve esistere nel catalogo prodotti affinché il sistema possa valorizzare correttamente la manodopera.

## Struttura del repository

```text
vehicle_maintenance_workshop/
├── data/       # Sequenze
├── models/     # Modelli Python e logica applicativa
├── security/   # Gruppi, record rules e ACL
├── static/     # Risorse statiche
└── views/      # Azioni, menu e viste XML

config/
└── odoo.conf   # Configurazione dell'istanza Docker

docker-compose.yml
TODO.md
README.md
```

## Stato dello sviluppo

Il modulo include il ciclo principale di gestione dell'officina: veicoli, tipologie di intervento, ricambi, stati dell'intervento e fatturazione.

Sono già implementati:

- Sequenza automatica degli interventi.
- Calcolo del costo totale.
- Calcolo della quantità residua.
- Vincoli sulle quantità dei ricambi.
- Collegamento tra intervento e fattura.
- Gruppi di sicurezza e record rules.

Il progetto è da considerarsi in evoluzione: alcuni comportamenti del TODO non sono ancora parte della configurazione ufficiale e richiedono ulteriori test prima dell'uso produttivo.

## Roadmap

Le attività successive sono documentate nel file [TODO.md](/D:/GitHub/Odoo-Manutenzione-Veicoli/TODO.md) e comprendono:

- Miglioramento della gestione delle transizioni di stato.
- Controllo dei dati prima della fatturazione.
- Prevenzione delle fatture duplicate.
- Gestione dei movimenti di magazzino.
- Dashboard, vista Kanban e storico delle manutenzioni.
- Test automatici sui modelli, sulla fatturazione e sulla sicurezza.
- Compatibilità multi-company e demo dati.

## Licenza

Il modulo è distribuito con licenza LGPL-3, come dichiarato nel manifest `__manifest__.py`.
