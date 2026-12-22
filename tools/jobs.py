"""Printable job sheets and the page about job exchanges for teens. Every figure and link was read at its source on 22 December 2026. Check them again once a year."""
BS = 'https://media.bs.ch/original_file/14c731d5a44171515e5a1ce3c3c7a919c09810c6/ferien-und-wochenjobs-fuer-jugendliche-mb-01-2026.pdf'
JARB = 'https://www.gesetze-im-internet.de/jarbschg/__5.html'
SRF = 'https://www.srf.ch/news/schweiz/leichte-arbeiten-ab-13-jahren-wie-jugendliche-noch-zu-sackgeldjobs-kommen'
DUEREN = 'https://www.kreis-dueren.de/microsite/Taschengeldboerse/medien/downloads/22.05.2026-Amt-52Vermerk-Merkblatt-2026.pdf'

S = {
'de': dict(slug='jobzettel.html', pdf='jobzettel.pdf', paper='A4', size='210mm 297mm', ratio='210/297', rows=16, home='de.html',
  title='Stundenzettel für Babysitten und Nebenjobs: Vorlage als PDF, gratis',
  desc='Gratis-Vorlage zum Ausdrucken: Stundenzettel für Babysitter, Schülerjobs und Taschengeldbörsen. Mit eigenem Namen, Stundenlohn und dem Namen deiner Organisation. Ohne Anmeldung.',
  h1='Stundenzettel für Babysitten und Nebenjobs', lead='Ausdrucken, Beginn und Ende eintragen, am Schluss zusammenzählen. So ist für beide Seiten klar, was zu zahlen ist.',
  fieldsTitle='Anpassen', name='Name', who='Für wen', rate='Stundenlohn', org='Organisation (optional)', orgHint='Zum Beispiel deine Taschengeldbörse',
  printText='Drucken oder als PDF sichern', blank='Leere Vorlage als PDF laden', private='Was du eingibst, bleibt auf deinem Gerät.',
  sheet='Jobzettel', cols=['Datum', 'Job', 'Von', 'Bis', 'Stunden', 'Betrag', 'Bezahlt'], total='Total', sign='Unterschrift',
  footTitle='Lieber automatisch?', foot='Die Gratis-App Pockey für iPhone zählt Zeit und Geld live mit. Ohne iPhone geht es im Browser: pockeyapp.com',
  howTitle='So füllt ihr ihn aus', how=['Macht den Stundenlohn ab, bevor die Arbeit beginnt.', 'Tragt Beginn und Ende gleich vor Ort ein.', 'Rechnet Minuten in Stunden um: 15 Minuten sind 0,25, 30 Minuten 0,5 und 45 Minuten 0,75.', 'Stunden mal Stundenlohn ergibt den Betrag. Kreuzt an, was bezahlt ist.'],
  orgTitle='Für Taschengeldbörsen und Kurse', orgText='Ihr dürft die Vorlage gratis ausdrucken, verteilen und auf eurer Website verlinken. Tragt oben den Namen eurer Organisation ein, dann steht er auf jedem Blatt.',
  links=[('sackgeldjobs.html', 'Sackgeldjobs und Taschengeldbörsen')], other='Babysitting time sheet in English'),
'en': dict(slug='babysitting-timesheet.html', pdf='babysitting-timesheet.pdf', paper='Letter', size='8.5in 11in', ratio='216/279', rows=14, home='index.html',
  title='Babysitting time sheet: free printable PDF template',
  desc='Free printable time sheet for babysitters, tutors and teen jobs. Add your name, hourly rate and organization, then print it or save it as a PDF. No sign-up.',
  h1='Printable time sheet for babysitting and side jobs', lead='Print it, write down start and end, add it up at the end. Both sides can see what is due.',
  fieldsTitle='Make it yours', name='Name', who='Working for', rate='Hourly rate', org='Organization (optional)', orgHint='For example your babysitting course',
  printText='Print or save as PDF', blank='Download the blank PDF', private='What you type stays on your device.',
  sheet='Time sheet', cols=['Date', 'Job', 'Start', 'End', 'Hours', 'Amount', 'Paid'], total='Total', sign='Signature',
  footTitle='Rather have it done for you?', foot='The free iPhone app Pockey counts your time and money live. No iPhone? Use it in your browser: pockeyapp.com',
  howTitle='How to fill it in', how=['Agree on the hourly rate before the job starts.', 'Write down start and end right there.', 'Turn minutes into hours: 15 minutes is 0.25, 30 minutes is 0.5 and 45 minutes is 0.75.', 'Hours times rate is the amount. Tick what has been paid.'],
  orgTitle='For courses and youth groups', orgText='You are welcome to print, share and link to this sheet for free. Enter the name of your organization above and it appears on every page.',
  links=[], other='Stundenzettel auf Deutsch'),
}

J = dict(slug='sackgeldjobs.html', title='Taschengeldbörse und Sackgeldjobs 2026: Regeln, Lohn und Adressen',
  desc='Ab welchem Alter dürfen Jugendliche jobben, wie lange und für wie viel Geld? Die Regeln für die Schweiz und Deutschland und Adressen von Sackgeldjob- und Taschengeldbörsen.',
  h1='Sackgeldjobs und Taschengeldbörsen', lead='Jugendliche helfen in der Nachbarschaft: Rasen mähen, einkaufen, Kinder hüten, das Handy erklären. Bei Jobbörsen sind dafür 10 bis 13 Franken oder 5 bis 8 Euro pro Stunde üblich.',
  updated='Stand: Dezember 2026',
  rules=[('Regeln in der Schweiz', [('Alter', 'Leichte Arbeiten sind ab 13 Jahren erlaubt.'), ('Während der Schulzeit', 'Höchstens 3 Stunden am Tag und 9 Stunden in der Woche.'), ('In den Ferien', 'Mit 13 und 14 höchstens 8 Stunden am Tag und 40 in der Woche, zwischen 6 und 18 Uhr und höchstens während der halben Ferien.')],
      f'Nach dem <a href="{BS}">Merkblatt 2026 der Berufsberatung Basel-Stadt</a>.'),
    ('Regeln in Deutschland', [('Alter', 'Leichte Arbeiten sind ab 13 Jahren erlaubt, wenn die Eltern einverstanden sind.'), ('Dauer', 'Mit 13 und 14 höchstens 2 Stunden am Tag.'), ('Uhrzeit', 'Nicht zwischen 18 und 8 Uhr und nicht vor oder während der Schule.')],
      f'Nach dem <a href="{JARB}">Jugendarbeitsschutzgesetz, § 5</a>. Viele Börsen vermitteln erst ab 14 Jahren.')],
  lists=[('Jobbörsen in der Schweiz', [
      ('Wädenswil ZH', 'ab 13 Jahren', '12 Franken', 'https://soziokultur.waedenswil.ch/sackgeldjob'),
      ('Zürich, Kreis 9', 'Oberstufe', '10 Franken', 'https://sackgeldjobs-kreis9.ch/'),
      ('Mittleres Wynental AG', 'ab 13 Jahren', 'ab 13 Franken', 'https://www.jugendarbeit-mittlereswynental.ch/sackgeldboersenjobs'),
      ('Kelleramt AG', 'ab 13 Jahren', '1 Fr. pro Altersjahr', 'https://jugendarbeit-kelleramt.ch/angebot/sackgeldjobs'),
      ('Lostorf und Obergösgen SO', 'ab 13 Jahren', '', 'https://ojalo.ch/angebot-0'),
      ('Bassersdorf ZH', '13 bis 18 Jahre', '', 'https://bassersdorf.smalljobs.ch')],
      f'Lohn pro Stunde, wie ihn die Börse nennt. Für Kelleramt nach <a href="{SRF}">SRF</a>.'),
    ('Taschengeldbörsen in Deutschland', [
      ('Kreis Düren', '14 bis 20 Jahre', 'ab 8 Euro', DUEREN),
      ('Jülich', '14 bis 20 Jahre', 'ab 8 Euro', 'https://www.juelich.de/taschengeldboerse'),
      ('Kaarst', '14 bis 17 Jahre', 'ab 7 Euro', 'https://buettger-treff.de/taschengeldboerse/'),
      ('Bruchsal', 'ab 14 Jahren', '5 Euro', 'https://www.bruchsal.de/leben/gesellschaft/kinder+_+jugend/taschengeldboerse'),
      ('Meißenheim', '14 bis 17 Jahre', 'ab 5 Euro', 'https://meissenheim.de/taschengeldboerse/'),
      ('Oberhausen', '14 bis 19 Jahre', 'ab 5 Euro', 'https://www.taschengeldboerse-oberhausen.de/nutzungsbedingungen/'),
      ('Ahlen', '14 bis 20 Jahre', 'ab 5 Euro', 'https://www.taschengeldboerse-ahlen.de/infos/'),
      ('Münster', '13 bis 17 Jahre', '', 'https://www.taschengeldboerse-muenster.de/de/jugendliche/'),
      ('Solingen', '15 bis 20 Jahre', '', 'https://jugend-solingen.de/aktuelle-kampagnen/taschengeldboerse/'),
      ('Amberg-Sulzbach', '13 bis 21 Jahre', '', 'https://www.taschengeldboerse-as.de/page_1_3.php')],
      'Empfohlener Lohn pro Stunde, wie ihn die Börse nennt.')],
  more='Deine Börse fehlt oder etwas stimmt nicht mehr? Schreib an <a href="mailto:pockeyapp@gmail.com">pockeyapp@gmail.com</a>.',
  stepsTitle='So startest du', steps=['Frag bei deiner Gemeinde oder Jugendarbeit, ob es eine Jobbörse gibt.', 'Sprich mit deinen Eltern. Viele Börsen brauchen ihre Unterschrift.', 'Mach Arbeit, Dauer und Lohn vor dem ersten Einsatz ab.', 'Schreib deine Stunden auf und kläre, wer versichert ist, falls etwas kaputtgeht.'],
  sheetTitle='Stunden aufschreiben', sheetText='Eine Gratis-Vorlage zum Ausdrucken, für Jugendliche und für Jobbörsen.', sheetCta='Zum Stundenzettel')
