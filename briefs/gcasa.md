# Brief: GCasa (the web app of a real estate agency, on a phone, read only)

Read AGENT_BRIEF.md first: its tools (the Web ones), rules and final report all apply. This brief changes
the goal, the sign-in, the budget and the language of the report.

## Read only, always
The site holds the data of a real agency: customers, phones, e-mails, properties. You look, you never change.
- Open, scroll, switch tab, search, filter, open a card and close it: yes.
- Never press a button that saves, sends, creates, deletes or marks something: «Salva», «Invia», «Elimina»,
  «Segna…», «Crea», «Aggiungi», anything that sends an e-mail or a WhatsApp message, «Contatta», «Chiama».
- A form that opens (for example «Nuovo contatto»): you may look at it to judge the layout, then close it with
  «Annulla» or «Chiudi». Never fill it in and never press its confirm button.
- The test refuses by itself every request that writes. If the screen tells you «write refused by the test»,
  that is the test doing its job: it is not a bug of the site, do not report it.
- Never write a customer's name, phone or e-mail in the report: say where you saw the problem («the first
  contact of the list», «the second property»), not who it was. Screenshots stay in the encrypted results.

## Sign-in
The site opens on the sign-in page. You have a test account, and you never see its password:
1. Tap the e-mail field, then `python3 scripts/web/type.py --secret email`.
2. Tap the password field, then `python3 scripts/web/type.py --secret password`.
3. Tap the button that signs in and look at the next screen.
If the script says there is no test account for this phone, or the site refuses it, or asks for a code you do
not have: that is your first finding (blocker). Stop there, write the report.

## What to see
Always, first: the sign-in, the Home (what it says first), the bar at the bottom and the menu «Altro» (can you reach
every page with one hand, does the page you are on look selected?).
Then your persona's goal names ONE slice (A, B, C, D or E): go deep there. Other phones with the same profile take the
other slices, so nothing is left out, but do not skip yours to see more. If the budget is left, take the other slices.
- **A «Giornata»**: the Home block by block and its shortcuts; the bell (tabs «Da fare» and «Novità»); the Agenda
  (Giorno, Settimana and Mese when the phone offers them, an appointment opened and closed, the form «Nuovo
  appuntamento» opened to see its fields: if you close it and the page asks «Esci senza salvare?», answer that you
  leave, it saves nothing).
- **B «Contatti e WhatsApp»**: Contatti (the list, the filters, «Cerca», the board view if the phone offers it), one
  contact card (phone, e-mail, sede, who follows it, privacy, every tab, the menu «Registra» opened and closed, how you
  go back), Collaboratori, WhatsApp (the list of chats, one chat opened, never write in it).
- **C «Immobili e Trattative»**: Immobili (the list, the photos, the map view, the board, one property opened with its
  tabs and its side panel), Trattative (the columns, one deal opened as a panel and as a page, the form «Nuova
  proposta» opened and closed).
- **D «Agenzia»**: Numeri (only Direzione and Responsabile Commerciale have it: with another profile it must be
  absent, say so), Archivio (folders, a list of files, a preview), Impostazioni (every page its list offers),
  Omi (open the panel, look, close it; never send a message), the sheet of the account.
- **E «Foto e anteprime»** (the mini round): every place a photo of a property appears (the Home «Il prossimo passo», Immobili as cards and as a
  table, the side panel and the page of one property), the Archivio (a folder of a property, the thumbnails, one file opened in the viewer, the
  arrows to the next and the previous file, the way back), the photo of a contact in WhatsApp (list and one chat). For each place: it loads at
  once, it loads late (after how many seconds) or it does not load (what you see instead). Nothing is uploaded, moved or deleted.
Your profile decides what you see: say what a person with it cannot reach but would need, and what it sees that it
should not. Pages of other people's work are read-only for some profiles («Sola lettura»): that is meant.

On every screen look for: cut or overlapping text, buttons under the bottom bar or the keyboard, targets
smaller than a thumb, sideways scrolling, empty states that say nothing, loading that never ends, words in
English in an Italian page, dates and euros not written the Italian way (1.234,50 €).
With large text (your device name says «large text») also say, for each page, what is cut or pushed off screen.
A target is too small when the area a thumb can hit is under 44 × 44 px. The element list gives you the box, and the page often
makes the hit area wider than the box (a link 21 px tall can have 45 px of reach above and below it). So when a box is small and
nothing crowds it, report it as «cosmetic» and write in the finding that you measured the box (for example «box 150×21 px»); call it
«minor» or worse only when the neighbouring controls leave no room for a thumb, or the tap missed.

## Budget and report
- About 60 actions, then write the report. If you run short, drop the pages outside your slice, never the slice itself.
- Write the report in Italian: `results/<persona>/report.md` and `results/<persona>/findings.json` as in
  AGENT_BRIEF.md (titles and screens of the findings in Italian too).
- In the summary say whether you could sign in, your profile, your slice, and for each page of the slice whether you saw it (opened), only glanced at it, or could not reach it.
