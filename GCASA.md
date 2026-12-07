# Test da telefono di GCasa

Copia del modello [pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) (MIT) configurata
per il gestionale GCasa. Qui non c'è codice del gestionale e non c'è nessun dato vero: solo la configurazione dei test.

GCasa è un'app web, quindi i «telefoni» sono browser da telefono (Playwright: Chromium con l'aspetto di un Android,
WebKit con l'aspetto di un iPhone), non emulatori con l'app installata. Il giro di default è già quello di GCasa.

## Cosa gira

Indirizzo: `https://16-22-176-49.sslip.io`. Brief: [briefs/gcasa.md](briefs/gcasa.md), referto in italiano.
Modello `sonnet`. Quattro telefoni, uno alla volta per profilo di GCasa:

| Persona | Telefono | Motore | Testo | Profilo con cui entra |
|---|---|---|---|---|
| `gcasa-and-piccolo` | Galaxy S8 (360 px) | Chromium | normale | Inside Sales |
| `gcasa-and-testo-grande` | Pixel 7 | Chromium | grande (pagina al 130 %) | Direzione |
| `gcasa-ios-piccolo` | iPhone 13 Mini (375 px) | WebKit | normale | Responsabile Commerciale |
| `gcasa-ios-testo-grande` | iPhone 15 Pro Max | WebKit | grande (pagina al 130 %) | Inside Sales |

Ogni telefono guarda Home, Contatti, scheda del contatto, Agenda, Trattative e Immobili.

## Solo lettura, a due livelli

1. Il brief dice di non premere nulla che salvi, invii, crei, cancelli o segni.
2. Il browser dei test rifiuta da sé ogni richiesta che scrive sul sito (tutto tranne GET, HEAD e OPTIONS); passa
   soltanto l'accesso (`^/api/api/auth/sign-in/email$`, in `WRITE_ALLOW` del workflow). Il rifiuto è detto
   all'agente («write refused by the test»), che non lo segnala come difetto. `wa.me` e gli indirizzi di WhatsApp
   sono nei `block_hosts`: nessun invio, nessuna mail.

## Account di prova: i secret da riempire

Un account per profilo; l'agente non vede mai la password: la scrive il browser (`type.py --secret`) e il processo
dell'agente non la riceve. A ogni telefono arriva solo la coppia del suo profilo.

| Secret | Contenuto |
|---|---|
| `GCASA_DIREZIONE_EMAIL` | e-mail dell'account di prova con profilo Direzione |
| `GCASA_DIREZIONE_PASSWORD` | la sua password |
| `GCASA_RESPONSABILE_COMMERCIALE_EMAIL` | e-mail dell'account di prova Responsabile Commerciale |
| `GCASA_RESPONSABILE_COMMERCIALE_PASSWORD` | la sua password |
| `GCASA_INSIDE_SALES_EMAIL` | e-mail dell'account di prova Inside Sales |
| `GCASA_INSIDE_SALES_PASSWORD` | la sua password |

Si riempiono dalla cartella del repo, senza mostrare il valore: `gh secret set GCASA_DIREZIONE_EMAIL` (chiede il valore
a terminale), e così per gli altri cinque. Senza un account il telefono lo dice nel referto come primo difetto e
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
gh workflow run agent-testers.yml -R Thomas-Piva/gcasa-mobile-testers   # i default sono già GCasa
gh run watch -R Thomas-Piva/gcasa-mobile-testers
bash scripts/collect.sh <run id>                                        # decifra, scrive runs/<id>/SUMMARY.md
```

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
- Su produzione l'account di prova vede i dati veri dell'agenzia, e il modello li legge nelle schermate. Per una prova
  con dati finti serve un ambiente di prova: si cambia solo `web_url` (`-f web_url=https://…`).
