# Brief: GCasa (the web app of a real estate agency, on a phone, everyday work that WRITES on a copy with invented data)

Read AGENT_BRIEF.md first: its tools (the Web ones), rules and final report all apply. This brief changes the goal, the
sign-in, the budget and the language of the report. It replaces the «read only» rule of briefs/gcasa.md with the rules below.

## What you may write, and what never
The site you test is a COPY started for this test, with invented data: nothing in it is real, and it is thrown away
after the test. You do the everyday work of your profile, and you write what that work writes.
- You may: create a contact, register the outcome of a call, set or postpone a reminder («Rimanda…»), create a
  property, open a deal («Nuova proposta»), create or move an appointment, and fill every form of those flows.
- Everything you create has a name that starts with «Test E2E» («Test E2E Rossi», «Test E2E Via Prova 1») and invented
  numbers and addresses: phone «+39 000 0000 0NN», e-mail «test-e2e-NN@esempio.test». Never a real person, never a real number.
- NEVER press anything that calls or sends outside the site: «Contatta», «Chiama», «Invia link privacy e consenso»,
  «Invia» in WhatsApp, anything that sends an e-mail or a WhatsApp message or publishes on a portal. If a screen offers one of
  those, look at it to judge the layout and cancel.
- NEVER upload a file (Archivio: no «Carica»), never empty the Cestino, never change Impostazioni, people, sedi, passwords
  or the two-step check, never delete what you did not create.
- If the site refuses something because of your profile, that is the profile doing its job: say what you tried and what the
  screen said, it may still be a defect if a button is offered that then refuses.

## Sign-in
The site opens on the sign-in page. You have a test account, and you never see its password:
1. Tap the e-mail field, then `python3 scripts/web/type.py --secret email`.
2. Tap the password field, then `python3 scripts/web/type.py --secret password`.
3. Tap the button that signs in and look at the next screen.
If the script says there is no test account for this phone, or the site refuses it, or asks for a code you do not have:
that is your first finding (blocker). Stop there, write the report.

## The everyday flows (do them in this order, for YOUR profile)
1. **New contact**: «Nuovo contatto» (the «+» or the page Contatti), fill name, phone, e-mail, source, save. Open its card:
   does every field say what you wrote? Try a wrong phone («abc») and a wrong e-mail once, and say what the form does.
2. **Outcome of a call**: on that contact, «Registra» › Chiamata, choose «Non risponde»; then on a second contact register
   «Sentito» with a reminder. Look at the card, the Storia, the number on the bar, the Home. The proposed reminder date:
   is it a working day? Does the card say the same thing in the header, in «Dettagli» and in the Storia?
3. **Reminder**: from the Home («Chiamate di oggi») or the card, «Rimanda…» to tomorrow and to a date you pick. Title,
   subtitle and Agenda must say the same new date.
4. **New property** (if your profile has it): «Nuovo immobile», minimal data, who follows it (the list of referents: does a
   person appear twice?). Open its card.
5. **Deal**: «Nuova proposta» on a property (if your profile has Trattative): fill it, save, open the deal as a panel and as a
   page. Do the counters of the tab and of the menu match what the list shows?
6. **Agenda**: a new appointment for your contact or property, open it, move it, look at Giorno, Settimana, Mese.
7. **Omi**: open the panel and ask THREE questions about how to do something («Come registro un esito?», «Come elimino un contatto?», «Come apro
   una trattativa?»). On this copy Omi is a MOCK: it answers the same sentence about searching, whatever you ask. Do not judge the
   content of the answer (it is not the real one); judge the panel: does it open and close, does the keyboard cover the field, is the
   answer readable, are there raw symbols (backticks, asterisks), can you go on working after. Only ask: never press an action Omi proposes.

On every step look for: wrong or double data, dates that move without a warning (a Sunday becoming a Monday), counters that
disagree with the list, texts with a wrong plural or case, a button offered to a profile that then refuses, cut or covered text,
targets under 44 px with no room (box measured: «cosmetic»), words in English, euros not written 1.234,50 €, a screen with no
empty state, a loading that never ends.

## Budget and report
- About 100 actions, then write the report; if you run short, drop the last flows, never the first three.
- Write the report in Italian: `results/<persona>/report.md` and `results/<persona>/findings.json` as in AGENT_BRIEF.md
  (titles and screens in Italian too).
- Every defect in report.md has: **Passi** (the exact taps and what you typed, numbered), **Cosa si vede** (what the screen shows),
  **Cosa dovrebbe succedere**, and the numbers of the screenshots. Names you invented may be written; never a real one.
- In the summary say whether you could sign in, your profile, and for each of the seven flows whether you did it, did part of it
  or could not reach it (and why).
