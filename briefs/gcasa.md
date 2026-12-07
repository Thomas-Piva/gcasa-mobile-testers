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

## What to see (your persona says what matters most to it, then cover the rest as far as the budget goes)
1. **Home**: what the page says first, the numbers and lists, the shortcuts.
2. **Contatti**: the list, the filters and the search («Cerca»), then open one contact: the card (phone,
   e-mail, sede, who follows it, privacy, the tabs at the bottom) and how you go back.
3. **Agenda**: the day, the week if the phone offers it, one appointment opened and closed.
4. **Trattative**: the list of the open deals and one deal opened.
5. **Immobili**: the list, the photos, one property opened (the card, its tabs).
6. The bar at the bottom and the menu «Altro»: can you reach every page above with one hand, and does the
   page you are on look selected?

On every screen look for: cut or overlapping text, buttons under the bottom bar or the keyboard, targets
smaller than a thumb, sideways scrolling, empty states that say nothing, loading that never ends, words in
English in an Italian page, dates and euros not written the Italian way (1.234,50 €).
With large text (your device name says «large text») also say, for each page, what is cut or pushed off screen.
A target is too small when the area a thumb can hit is under 44 × 44 px. The element list gives you the box, and the page often
makes the hit area wider than the box (a link 21 px tall can have 45 px of reach above and below it). So when a box is small and
nothing crowds it, report it as «cosmetic» and write in the finding that you measured the box (for example «box 150×21 px»); call it
«minor» or worse only when the neighbouring controls leave no room for a thumb, or the tap missed.

## Budget and report
- About 60 actions, then write the report. If you run short, drop the pages that matter least to your persona.
- Write the report in Italian: `results/<persona>/report.md` and `results/<persona>/findings.json` as in
  AGENT_BRIEF.md (titles and screens of the findings in Italian too).
- In the summary say whether you could sign in and which of the six areas you covered.
