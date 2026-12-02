# TODO — Odoo Vehicle Workshop Management

## Obiettivo del progetto

Realizzare un modulo Odoo per la gestione completa di un'officina meccanica, dalla registrazione dei veicoli alla gestione degli interventi, dei ricambi utilizzati e della fatturazione.

Il progetto deve dimostrare:
- Conoscenza della struttura modulare di Odoo.
- Capacità di modellare dati e relazioni tra modelli.
- Integrazione con i moduli standard di Odoo.
- Gestione di workflow e regole di business.
- Attenzione alla sicurezza, alla qualità del codice e all'esperienza utente.

---

# 1. Correttezza e affidabilità dei dati

- [x] **Correggere il calcolo del costo totale dell'intervento.**  
  Assicurarsi che il totale venga aggiornato quando cambiano le ore lavorate, i ricambi utilizzati, le quantità o i relativi costi.

- [x] **Rivedere la gestione dei costi dei ricambi.**  
  Ogni riga di ricambio deve conservare il costo unitario applicato al momento dell'intervento, senza modificare involontariamente il costo del prodotto nel catalogo.

- [x] **Distinguere costo e prezzo di vendita.**  
  Separare il costo sostenuto dall'officina per un prodotto dal prezzo applicato al cliente in fattura.

- [x] **Rivedere la gestione delle quantità dei ricambi.**  
  Consentire quantità decimali per prodotti come olio, liquidi e materiali di consumo, utilizzando le unità di misura appropriate.

- [x] **Correggere il calcolo della prossima manutenzione.**  
  Assicurarsi che la data venga aggiornata quando cambiano la data dell'ultima manutenzione o gli altri dati da cui dipende.

- [x] **Verificare tutte le dipendenze dei campi calcolati.**  
  Evitare che i valori visualizzati diventino obsoleti dopo la modifica dei dati collegati.

---

# 2. Gestione dei ricambi e del magazzino

- [x] **Migliorare l'associazione tra tipologie di intervento e ricambi.**  
  Ogni tipologia di intervento deve poter indicare quali prodotti sono necessari e in quale quantità.

- [x] **Gestire automaticamente i ricambi suggeriti.**  
  Quando vengono selezionate una o più tipologie di intervento, aggiungere alle righe dei ricambi quelli previsti, evitando duplicati e preservando le modifiche già effettuate dall'utente.

- [ ] **Verificare la disponibilità dei prodotti.**  
  Impedire l'utilizzo di quantità superiori a quelle effettivamente disponibili.

- [ ] **Integrare la gestione del magazzino con i meccanismi standard di Odoo.**  
  Valutare l'utilizzo dei movimenti di magazzino per registrare prelievi, consumi, resi e rettifiche.

- [ ] **Gestire il ripristino delle quantità in caso di annullamento.**  
  Se un intervento viene annullato, assicurarsi che i ricambi precedentemente prelevati vengano gestiti correttamente.

- [ ] **Aggiungere un sistema di segnalazione delle scorte basse.**  
  Evidenziare i prodotti che stanno raggiungendo una soglia minima di disponibilità.

---

# 3. Workflow degli ordini di lavoro

- [ ] **Definire le regole di transizione degli stati.**  
  Ogni passaggio di stato deve rispettare le condizioni previste dal processo dell'officina.

- [ ] **Impedire la fatturazione di interventi incompleti.**  
  Verificare che siano presenti tutte le informazioni necessarie prima di consentire la creazione della fattura.

- [ ] **Impedire la creazione di fatture duplicate.**  
  Un ordine di lavoro già fatturato non deve poter generare una seconda fattura involontariamente.

- [ ] **Gestire correttamente l'annullamento degli interventi.**  
  Definire cosa accade ai ricambi, ai movimenti di magazzino e alle eventuali fatture collegate.

- [ ] **Limitare le modifiche dopo la fatturazione.**  
  Evitare che la modifica di un intervento fatturato alteri retroattivamente i dati economici della fattura.

- [ ] **Aggiungere conferme e validazioni nelle operazioni importanti.**  
  Rendere più sicure le azioni di conferma, completamento, fatturazione e annullamento.

---

# 4. Integrazione con la fatturazione Odoo

- [ ] **Migliorare la creazione delle fatture.**  
  Generare le righe della fattura utilizzando i prezzi di vendita corretti per ricambi e manodopera.

- [ ] **Collegare ogni fattura al relativo ordine di lavoro.**  
  Rendere possibile risalire dalla fattura all'intervento che l'ha generata.

- [ ] **Aggiungere uno Smart Button per le fatture nella scheda del veicolo.**  
  Dalla scheda di un veicolo deve essere possibile aprire direttamente l'elenco delle fatture associate a quel veicolo, visualizzando il numero di fatture presenti.

- [ ] **Aggiungere uno Smart Button per gli ordini di lavoro nella scheda del veicolo.**  
  Permettere di consultare rapidamente tutti gli interventi effettuati sul veicolo.

- [ ] **Aggiungere uno Smart Button per il veicolo nella scheda della fattura.**  
  Dalla fattura deve essere possibile raggiungere direttamente il veicolo a cui si riferisce l'intervento.

- [ ] **Gestire correttamente le fatture non legate a un ordine di lavoro.**  
  L'integrazione con il modulo officina non deve rendere obbligatorio il collegamento a un ordine di lavoro per tutte le fatture standard di Odoo.

- [ ] **Verificare il comportamento con imposte e conti contabili.**  
  Assicurarsi che le righe generate utilizzino le configurazioni contabili e fiscali previste da Odoo.

---

# 5. Miglioramenti alla gestione dei veicoli

- [ ] **Aggiungere lo storico del chilometraggio.**  
  Registrare le variazioni del chilometraggio nel tempo, evitando di conservare soltanto l'ultimo valore.

- [ ] **Visualizzare lo storico delle manutenzioni.**  
  Dalla scheda del veicolo deve essere possibile consultare gli interventi precedenti.

- [ ] **Mostrare i costi complessivi del veicolo.**  
  Rendere disponibili il totale speso per gli interventi e lo storico dei costi.

- [ ] **Migliorare la gestione delle scadenze.**  
  Evidenziare le manutenzioni future e quelle che risultano scadute.

- [ ] **Aggiungere una cronologia delle attività del veicolo.**  
  Riunire in una vista facilmente consultabile gli interventi, le fatture e le manutenzioni registrate.

---

# 6. Interfaccia utente e usabilità

- [ ] **Migliorare la scheda del veicolo.**  
  Organizzare le informazioni in sezioni chiare e rendere immediatamente accessibili gli ordini di lavoro, le fatture e lo storico.

- [ ] **Aggiungere una vista Kanban degli ordini di lavoro.**  
  Permettere di visualizzare gli interventi raggruppati per stato.

- [ ] **Aggiungere filtri e raggruppamenti utili.**  
  Consentire di filtrare gli interventi per veicolo, cliente, stato, data e tipologia.

- [ ] **Migliorare le viste elenco.**  
  Mostrare le informazioni più importanti senza dover aprire ogni singolo record.

- [ ] **Aggiungere indicatori visivi per gli interventi urgenti o in ritardo.**  
  Facilitare l'individuazione delle attività che richiedono attenzione.

- [ ] **Valutare una dashboard dell'officina.**  
  Mostrare il numero di interventi aperti, completati, fatturati e in ritardo.

---

# 7. Sicurezza e gestione degli utenti

- [ ] **Definire gruppi di utenti distinti.**  
  Prevedere almeno i ruoli di meccanico, responsabile dell'officina e amministratore.

- [ ] **Definire i permessi per ciascun gruppo.**  
  Stabilire chi può creare, modificare, confermare, completare, fatturare e annullare gli ordini di lavoro.

- [ ] **Verificare i permessi di accesso per tutti i modelli.**  
  Assicurarsi che anche i modelli delle righe di ricambio abbiano ACL coerenti.

- [ ] **Rivedere le Record Rules.**  
  Evitare che le regole di accesso siano troppo restrittive o permettano agli utenti di accedere a dati non autorizzati.

- [ ] **Verificare l'integrazione con i permessi standard di Odoo.**  
  Evitare di compromettere la gestione di fatture, prodotti, clienti e magazzino.

- [ ] **Valutare la compatibilità multi-company.**  
  Assicurarsi che i dati di un'azienda non siano accessibili o modificabili da utenti di un'altra azienda.

---

# 8. Test e qualità del modulo

- [ ] **Aggiungere test per la creazione degli ordini di lavoro.**  
  Verificare la generazione automatica dei riferimenti e la corretta associazione del veicolo.

- [ ] **Aggiungere test per il calcolo dei costi.**  
  Verificare i totali al variare delle quantità, dei prezzi e delle ore lavorate.

- [ ] **Aggiungere test per la gestione dei ricambi.**  
  Verificare disponibilità, quantità utilizzate e aggiornamento delle righe.

- [ ] **Aggiungere test per il workflow.**  
  Verificare che le transizioni di stato non consentite vengano bloccate.

- [ ] **Aggiungere test per la fatturazione.**  
  Verificare la creazione delle fatture, il collegamento con gli ordini di lavoro e la prevenzione dei duplicati.

- [ ] **Aggiungere test per la sicurezza.**  
  Verificare che ciascun gruppo possa eseguire soltanto le operazioni autorizzate.

- [ ] **Testare i casi limite.**  
  Considerare annullamenti, dati mancanti, quantità insufficienti, modifiche successive alla fatturazione e operazioni concorrenti sul magazzino.

- [ ] **Verificare il modulo su un database Odoo pulito.**  
  Assicurarsi che installazione, aggiornamento e disinstallazione non producano errori.

---

# 9. Preparazione del repository GitHub

- [ ] **Creare un README in inglese.**  
  Descrivere il progetto, le funzionalità, le tecnologie utilizzate, l'architettura e le istruzioni di installazione.

- [ ] **Aggiungere screenshot delle principali funzionalità.**  
  Mostrare le schede dei veicoli, gli ordini di lavoro, la gestione dei ricambi e la fatturazione.

- [ ] **Aggiungere un diagramma dell'architettura.**  
  Rappresentare le relazioni tra veicoli, clienti, ordini di lavoro, tipologie di intervento, ricambi e fatture.

- [ ] **Documentare i gruppi di sicurezza.**  
  Spiegare i ruoli previsti e le relative autorizzazioni.

- [ ] **Documentare l'installazione del modulo.**  
  Indicare la versione di Odoo supportata, le dipendenze e i passaggi necessari per installarlo.

- [ ] **Aggiungere una licenza open source.**  
  Scegliere una licenza adatta alla distribuzione pubblica del modulo e dichiararla chiaramente nel repository.

- [ ] **Aggiungere un file `.gitignore`.**  
  Escludere configurazioni locali, cache, file temporanei, log e altri elementi non necessari.

- [ ] **Rimuovere dati sensibili.**  
  Non pubblicare credenziali, database reali, informazioni personali dei clienti o dati identificativi dei veicoli.

- [ ] **Preparare dati demo.**  
  Creare esempi realistici ma fittizi per permettere a chi visita il repository di comprendere il funzionamento del modulo.

- [ ] **Aggiungere una roadmap al README.**  
  Mostrare le funzionalità completate e quelle pianificate.

- [ ] **Definire una strategia di versionamento.**  
  Utilizzare versioni e tag Git per identificare le release del progetto.

- [ ] **Valutare una GitHub Action per i test automatici.**  
  Automatizzare almeno i controlli principali a ogni modifica del repository.

---

# 10. Funzionalità aggiuntive — Obiettivi futuri

- [ ] **Aggiungere un calendario degli interventi.**  
  Consentire di pianificare gli appuntamenti e visualizzare il carico di lavoro dell'officina.

- [ ] **Aggiungere un sistema di promemoria per le manutenzioni.**  
  Segnalare ai clienti le manutenzioni periodiche o le scadenze imminenti.

- [ ] **Aggiungere statistiche economiche.**  
  Analizzare ricavi, costi dei ricambi, costi della manodopera e redditività degli interventi.

- [ ] **Aggiungere statistiche sui veicoli.**  
  Mostrare quali veicoli richiedono più interventi e quali tipologie di manutenzione sono più frequenti.

- [ ] **Valutare la gestione dei fornitori.**  
  Collegare i ricambi utilizzati ai relativi fornitori e ai costi di acquisto.

---

# Priorità di sviluppo

## Priorità alta — Affidabilità

- [ ] Correggere i calcoli e le dipendenze dei campi.
- [ ] Separare costi e prezzi di vendita.
- [ ] Rendere affidabile la gestione delle quantità e delle disponibilità.
- [ ] Consolidare il workflow degli ordini di lavoro.
- [ ] Prevenire fatture duplicate.
- [ ] Verificare permessi e regole di accesso.

## Priorità media — Funzionalità e usabilità

- [ ] Aggiungere gli Smart Button tra veicoli, ordini di lavoro e fatture.
- [ ] Migliorare la gestione dei ricambi suggeriti dalle tipologie di intervento.
- [ ] Aggiungere lo storico del chilometraggio.
- [ ] Migliorare le viste Kanban, elenco e form.
- [ ] Aggiungere una dashboard dell'officina.

## Priorità finale — Portfolio GitHub

- [ ] Completare i test automatici.
- [ ] Preparare README e documentazione.
- [ ] Aggiungere screenshot e diagrammi.
- [ ] Preparare dati demo.
- [ ] Verificare installazione e aggiornamento su database pulito.
- [ ] Pubblicare una prima release stabile.

---

## Criterio di completamento del progetto

Il progetto può essere considerato pronto per essere presentato nel portfolio quando:

- Il modulo si installa correttamente su una versione pulita di Odoo.
- Il ciclo completo di un intervento, dalla creazione alla fatturazione, funziona senza errori.
- I dati economici e di magazzino sono coerenti.
- Le autorizzazioni impediscono operazioni non consentite.
- Le principali funzionalità sono coperte da test.
- README, screenshot e documentazione permettono a un altro sviluppatore di comprendere e provare il modulo.