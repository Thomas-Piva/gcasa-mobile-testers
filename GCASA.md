# Test da telefono di GCasa

Copia del modello [pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) (MIT) configurata
per il gestionale GCasa. Qui non c'è codice del gestionale e non c'è nessun dato vero: solo la configurazione dei test.

GCasa è un'app web, quindi i «telefoni» sono browser da telefono (Playwright: Chromium con l'aspetto di un Android,
WebKit con l'aspetto di un iPhone), non emulatori con l'app installata. Il giro di default è già quello di GCasa.

## Cosa gira

Indirizzo: **non è la produzione**. Il giro gira su una copia temporanea con i dati inventati della prova, raggiunta da un
tunnel pubblico che dura quanto il giro: l'indirizzo si dà a ogni lancio (`-f web_url=https://…`) e non c'è un default,
così un lancio senza indirizzo si ferma invece di andare in produzione. Brief: [briefs/gcasa.md](briefs/gcasa.md),
referto in italiano. Modello `sonnet`. Quattro telefoni; due telefoni insieme non usano mai lo stesso account (si
disconnetterebbero a vicenda), quindi Inside Sales ha due account:

| Persona | Telefono | Motore | Testo | Profilo con cui entra |
|---|---|---|---|---|
| `gcasa-and-piccolo` | Galaxy S8 (360 px) | Chromium | normale | Inside Sales (Deborah, Morbegno) |
| `gcasa-and-testo-grande` | Pixel 7 | Chromium | grande (pagina al 130 %) | Direzione |
| `gcasa-ios-piccolo` | iPhone 13 Mini (375 px) | WebKit | normale | Responsabile Commerciale |
| `gcasa-ios-testo-grande` | iPhone 15 Pro Max | WebKit | grande (pagina al 130 %) | Inside Sales (Giorgia, Colico) |

Ogni telefono guarda Home, Contatti, scheda del contatto, Agenda, Trattative e Immobili. La prova si apre già entrata come
Direzione: il workflow mette il cookie `prova=fuori` (`COOKIES`), così ogni telefono parte dalla pagina di accesso e
entra con il suo account.

## Solo lettura, a due livelli

1. Il brief dice di non premere nulla che salvi, invii, crei, cancelli o segni.
2. Il browser dei test rifiuta da sé ogni richiesta che scrive sul sito (tutto tranne GET, HEAD e OPTIONS); passa
   soltanto l'accesso (`^/api/api/auth/sign-in/email$`, in `WRITE_ALLOW` del workflow). Il rifiuto è detto
   all'agente («write refused by the test»), che non lo segnala come difetto. `wa.me` e gli indirizzi di WhatsApp
   sono nei `block_hosts`: nessun invio, nessuna mail.

## Account di prova: i secret da riempire

Un account per telefono con lo stesso profilo (quattro profili in uso: Direzione, Responsabile Commerciale, due Inside Sales); l'agente non vede mai la password: la scrive il browser (`type.py --secret`) e il processo
dell'agente non la riceve. A ogni telefono arriva solo la coppia del suo profilo.

| Secret | Contenuto |
|---|---|
| `GCASA_DIREZIONE_EMAIL` | e-mail dell'account di prova con profilo Direzione |
| `GCASA_DIREZIONE_PASSWORD` | la sua password |
| `GCASA_RESPONSABILE_COMMERCIALE_EMAIL` | e-mail dell'account di prova Responsabile Commerciale |
| `GCASA_RESPONSABILE_COMMERCIALE_PASSWORD` | la sua password |
| `GCASA_INSIDE_SALES_EMAIL` | e-mail dell'account di prova Inside Sales |
| `GCASA_INSIDE_SALES_PASSWORD` | la sua password |
| `GCASA_INSIDE_SALES_2_EMAIL` | e-mail del secondo account di prova Inside Sales |
| `GCASA_INSIDE_SALES_2_PASSWORD` | la sua password |

Si riempiono dalla cartella del repo, senza mostrare il valore: `gh secret set GCASA_DIREZIONE_EMAIL` (chiede il valore
a terminale), e così per gli altri sette. Con i dati inventati della prova sono gli account e la password della prova, non quelli di una persona. Senza un account il telefono lo dice nel referto come primo difetto e
prova solo le pagine che non chiedono l'accesso. `CLAUDE_CODE_OAUTH_TOKEN` (il modello) è già impostato: non si tocca.

## Referti cifrati

Tutto ciò che si può leggere (schermate, referti, log) è cifrato con `results_public.pem` prima del caricamento,
perché i log di un repo pubblico sono pubblici. La chiave privata resta su questo computer, in
`~/.mobile-agent-testers/Thomas-Piva_gcasa-mobile-testers.pem` (permessi 600), e non va mai nel repo.

**Già fatto il 07/12:** la coppia di chiavi, il secret `ARTIFACT_PASSPHRASE` e `results_public.pem` sul main (non serve lanciare
`./setup.sh`, che farebbe le stesse cose e al massimo salterebbe quello che c'è). Il workflow si rifiuta di partire se
`results_public.pem` è ancora quello del modello.

## Lanciare il giro

```bash
gh workflow run agent-testers.yml -R Thomas-Piva/gcasa-mobile-testers -f web_url=https://<il tunnel>   # il resto è già GCasa
gh run watch -R Thomas-Piva/gcasa-mobile-testers
bash scripts/collect.sh <run id>                                        # decifra, scrive runs/<id>/SUMMARY.md
```

## Giro completo: 3 profili su 4 telefoni (13/12)

Dodici persone `gcasa-giro-<telefono>-<profilo>` (telefoni `s8`, `p7`, `i13`, `i15`; profili `dir`, `rc`, `is`): ogni profilo
passa sui quattro telefoni e ogni persona ha una fetta del brief (A Giornata, B Contatti e WhatsApp, C Immobili e Trattative,
D Agenzia), così i quattro telefoni dello stesso profilo coprono tutte le sezioni. Due telefoni insieme non possono avere lo
stesso account, quindi sono quattro lanci in fila, ognuno con tre profili diversi:

| Lancio | `web_personas` |
|---|---|
| 1 | `gcasa-giro-s8-dir,gcasa-giro-p7-rc,gcasa-giro-i13-is` |
| 2 | `gcasa-giro-p7-dir,gcasa-giro-i13-rc,gcasa-giro-i15-is` |
| 3 | `gcasa-giro-i13-dir,gcasa-giro-i15-rc,gcasa-giro-s8-is` |
| 4 | `gcasa-giro-i15-dir,gcasa-giro-s8-rc,gcasa-giro-p7-is` |

`gh workflow run agent-testers.yml -R Thomas-Piva/gcasa-mobile-testers -f web_url=https://<il tunnel> -f web_personas=<la riga>`.
Il costo è di circa 0,45 $ a telefono (dodici: circa 5,4 $).

## Mini-giro: foto e anteprime (13/12)

Sei persone `gcasa-foto-<telefono>-<profilo>` (telefoni `s8` e `i13`; profili `dir`, `rc`, `is`) con la fetta E del brief: le foto degli
immobili (Home, Immobili a schede e a tabella, pannello e pagina), l'Archivio (miniature e un file nel visualizzatore) e la foto dei
contatti in WhatsApp. Serve la copia di prova con `URL_PUBBLICA_DELLA_PROVA` uguale all'indirizzo del tunnel (PR gcasa-crm #2830): senza,
la prova scrive indirizzi `127.0.0.1` che un telefono non raggiunge e niente di tutto questo si carica. Due lanci in fila:

| Lancio | `web_personas` |
|---|---|
| 1 | `gcasa-foto-s8-dir,gcasa-foto-i13-rc,gcasa-foto-s8-is` |
| 2 | `gcasa-foto-i13-dir,gcasa-foto-s8-rc,gcasa-foto-i13-is` |

## Giro che scrive: il lavoro di ogni giorno sulla copia (13/12)

Sei persone `gcasa-scrive-<telefono>-<profilo>` (telefoni `s8` e `i13`; profili `dir`, `rc`, `is`) con il brief `briefs/gcasa-scrive.md`:
nuovo contatto, esito di una chiamata, richiamo e «Rimanda…», nuovo immobile, trattativa, appuntamento, tre domande a Omi. Scrivono
SOLO se il lancio ha `-f brief=briefs/gcasa-scrive.md` e `web_url` è un tunnel veloce (`.trycloudflare.com`, una copia con dati
inventati): in ogni altro caso il workflow resta in sola lettura (`READ_ONLY`). Su questa copia Omi è un modello finto: si giudica il
pannello, non la risposta. Dal #2841 la copia va avviata con `PROVA_SENZA_OBBLIGO_2FA=1`. Due lanci in fila:

| Lancio | `web_personas` |
|---|---|
| 1 | `gcasa-scrive-s8-dir,gcasa-scrive-i13-rc,gcasa-scrive-s8-is` |
| 2 | `gcasa-scrive-i13-dir,gcasa-scrive-s8-rc,gcasa-scrive-i13-is` |

## Costo

Il modello fa pagare l'uso, non i runner (gratis su un repo pubblico). Nelle prove del modello un telefono costa circa
0,15-0,55 $ con 30 azioni; qui il brief ne chiede circa 60, quindi circa 2 $ per i quattro con `sonnet` (`-f model=haiku` per
spendere meno, con referti meno precisi). La variabile del repo `MAX_BUDGET_USD` (1,5 $ se manca) è una rete di
sicurezza per telefono, non un obiettivo: un telefono fermato da quel tetto non scrive il referto.

## Limiti da sapere

- Non sono Safari e Chrome veri: sono WebKit e Chromium di Playwright con l'aspetto di quei telefoni.
- «Testo grande» è la pagina ingrandita al 130 % (il sito vede un telefono più stretto), non il testo di sistema di
  iOS o Android. Trova i testi tagliati e i bottoni spinti fuori schermo; non prova il Dynamic Type.
- Niente «aggiungi a Home» né installazione della PWA: si provano a mano su un telefono vero.
- Mai sulla produzione: lì un account di prova vedrebbe i dati veri dell'agenzia e il modello li leggerebbe nelle schermate.
  Per questo il giro va sulla copia con dati inventati; l'indirizzo del tunnel è un input del giro e un repo pubblico
  mostra gli input: il tunnel deve vivere solo per il giro, e la copia contiene solo dati inventati.
