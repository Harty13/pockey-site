"""Texts of the rate guides. Every figure was read at its source on 20 December 2026, the German minimum wage for 2027 on 24 December. Check them again once a year."""
SRK = 'https://www.srk-bern.ch/sites/default/files/2026-05/RZ_BIL_Babysitting_Merkblatt_A4_DE_2026-05.pdf'
QUITT = 'https://go-quitt.de/en/what-is-an-appropriate-hourly-wage-for-babysitters/'
DIHK = 'https://www.dihk.de/de/serviceportal/fuer-gewerbetreibende-unternehmer/recht-regeln-und-sicherheit/mindestlohn-und-minijobs-lohnabrechnung-ab-januar-anpassen--194616'
MILOG = 'https://www.gesetze-im-internet.de/milog/__22.html'
CARE = 'https://www.care.com/c/how-much-does-a-babysitter-cost/'
URBAN = 'https://www.fox5ny.com/money/babysitting-rates-2026-what-parents-should-budget'
G = {
'de': dict(slug='babysitter-stundenlohn.html', title='Babysitter-Stundenlohn 2027: Schweiz und Deutschland',
  desc='Was kostet Babysitten pro Stunde? Die Tarife des Roten Kreuzes für 13- bis 25-Jährige, übliche Löhne in Deutschland und was bei mehreren Kindern, nachts und für die Fahrt dazukommt.',
  h1='Was kostet Babysitten pro Stunde?', lead='In der Schweiz empfiehlt das Rote Kreuz 8 bis 18 Franken, je nach Alter. In Deutschland verdienen Erwachsene ab 2027 mindestens 14,60 Euro, angestellt sind es im Schnitt gut 18 Euro.',
  updated='Stand: Dezember 2026', try_='Rechnen', calc='Deinen Lohn berechnen', calcText='Trag Beginn, Ende und Stundenlohn ein. Der Rechner zeigt den Betrag, auch über Mitternacht.',
  tables=[('Schweiz', 'CHF', [('13 bis 15 Jahre', '8–12 Franken', 10), ('16 bis 25 Jahre', '13–18 Franken', 15)],
     f'Empfehlung des Schweizerischen Roten Kreuzes für zwei Kinder, <a href="{SRK}">Merkblatt vom Mai 2026</a>. Manche Ratgeber nennen noch ältere, tiefere Ansätze.'),
    ('Deutschland', 'EUR', [('Mindestlohn ab 1. Januar 2027', '14,60 Euro', 14.6), ('Durchschnitt, angestellt', '18,25 Euro', 18.25)],
     f'Angaben der <a href="{DIHK}">DIHK</a> und des <a href="{QUITT}">Haushaltshilfe-Reports 2026 von quitt</a>, beides brutto. Bis Ende 2026 liegt der Mindestlohn bei 13,90 Euro. Im Minijob sind 2027 im Schnitt bis zu 633 Euro im Monat erlaubt. Für Jugendliche unter 18 ohne abgeschlossene Ausbildung <a href="{MILOG}">gilt er nicht</a>, dort ist der Lohn Absprache.')],
  facts=[('Drittes Kind', 'Das Rote Kreuz empfiehlt 2 Franken mehr pro Stunde. Mehr als drei Kinder soll eine Person nicht hüten.'),
    ('Fahrt', 'Fahrkosten bezahlen die Eltern zusätzlich.'),
    ('Nach 22 Uhr', 'Es soll möglich sein, vor Ort zu schlafen. Für eine Übernachtung sind mindestens 50 Franken pauschal empfohlen.'),
    ('Alter und Erfahrung', 'Auch Ausbildung, Erfahrung und zusätzliche Aufgaben bestimmen, wie hoch der Lohn ist.')],
  factsTitle='Was dazukommt', factsNote='Nach dem Merkblatt des Roten Kreuzes für die Schweiz.', talk='So sprecht ihr über Geld',
  steps=['Macht den Stundenlohn vor dem ersten Abend ab, nicht erst an der Tür.', 'Klärt, was mit der Fahrt ist und ob angebrochene Stunden voll zählen.', 'Schreibt Beginn und Ende auf. So ist am Schluss klar, was zu zahlen ist.', 'Schaut den Lohn einmal im Jahr neu an.'],
  other='Babysitting rates in the US'),
'en': dict(slug='babysitting-rates.html', title='Babysitting rates 2026: how much per hour?',
  desc='What babysitters earn per hour in the US in 2026, for one, two and three kids, by city, and how to agree on a fair rate as a teen.',
  h1='How much should babysitting cost per hour?', lead='Between about $18 and $30 an hour in the US in 2026, depending on the city, the number of kids and the sitter’s experience.',
  updated='Updated December 2026', try_='Calculate', calc='Work out your pay', calcText='Enter start, end and hourly rate. The calculator shows the total, also past midnight.',
  tables=[('National average', 'USD', [('One child, booked', '$26.24', 26.24), ('Two children, booked', '$29.87', 29.87), ('Asking rate, posted', '$19.81', 19.81)],
     f'Booked rates are from UrbanSitter, <a href="{URBAN}">reported in February 2026</a>. The asking rate is the average starting rate that sitters post on <a href="{CARE}">Care.com</a>, so the two are not directly comparable.'),
    ('By city, one child', 'USD', [('San Francisco', '$29.63', 29.63), ('Seattle', '$27.70', 27.7), ('Dallas/Fort Worth', '$19.25', 19.25), ('San Antonio', '$18.21', 18.21)],
     f'UrbanSitter booking data, <a href="{URBAN}">reported in February 2026</a>.')],
  facts=[('Each extra child', 'Many parents add $0.50 to $1 an hour for each additional child, says Care.com.'),
    ('Babies', 'For an infant, parents may add $1 to $2 an hour.'),
    ('You are a teen', 'These averages include experienced adults. If you are just starting out, ask what neighbors and friends pay and begin below the average for your city.'),
    ('Extra tasks', 'Driving, cooking, homework help or a first aid course are good reasons to ask for more.')],
  factsTitle='What changes the rate', factsNote='', talk='How to talk about money',
  steps=['Agree on the hourly rate before the first evening, not at the door.', 'Settle how you get home and whether a started hour counts in full.', 'Write down when you start and finish, so the total is clear to both sides.', 'Look at the rate again once a year.'],
  other='Babysitter-Stundenlohn in der Schweiz und in Deutschland'),
}

# Other side jobs. Read at the sources on 26 December 2026.
UNICUM = 'https://www.unicum.de/nachhilfe-geben/als-student'
STIP = 'https://www.mystipendium.de/geld/nachhilfe-geben'
KOSTEN = 'https://www.kostenverstehen.ch/richtpreis/nachhilfe-stundensatz'
TEEN = 'https://yourteenmag.com/stuff-we-love/how-much-to-charge-for-jobs'
TUTOR = 'https://www.care.com/c/how-much-does-a-tutor-cost/'
LAWN = 'https://www.homeadvisor.com/cost/lawn-and-garden/maintain-a-lawn'
PETS = 'https://www.pupline.app/research/pet-care-cost'
G2 = {
'de': dict(slug='nachhilfe-stundenlohn.html', title='Nachhilfe-Stundenlohn: Was Schüler und Studierende verlangen',
  desc='Was kostet Nachhilfe pro Stunde? Übliche Preise in der Schweiz und in Deutschland für Schüler, Studierende und Lehrpersonen, und wie du deinen Lohn festlegst.',
  h1='Was kostet Nachhilfe pro Stunde?', lead='Studierende verlangen in Deutschland meist 15 bis 25 Euro. In der Schweiz sind bei Gymnasiasten und Studierenden 25 bis 45 Franken üblich.',
  updated='Stand: Dezember 2026', try_='Rechnen', calc='Deinen Lohn berechnen', calcText='Trag Beginn, Ende und Stundenlohn ein. Der Rechner zeigt, was du bekommst.', calcName='Zum Rechner',
  tables=[('Schweiz', 'CHF', [('Gymnasiasten und Studierende', '25–45 Franken', 35), ('Institut oder viel Erfahrung', '55–85 Franken', 70), ('Ausgebildete Lehrpersonen', '95–160 Franken', 120)],
     f'Richtwerte von <a href="{KOSTEN}">kostenverstehen.ch</a>, Stand Januar 2026. Die Seite sagt nicht, woher ihre Zahlen stammen.'),
    ('Deutschland', 'EUR', [('Einfacher Stoff, jüngere Kinder', '15–18 Euro', 16), ('Mittel- und Oberstufe', '18–25 Euro', 20), ('Schwieriger Stoff, viel Erfahrung', '20–30 Euro', 25)],
     f'Richtwerte für Studierende von <a href="{UNICUM}">UNICUM</a>, August 2026. Der Median für private Nachhilfe liegt laut <a href="{STIP}">myStipendium</a> bei 20 Euro. Wer selbstständig Nachhilfe gibt, meldet das dort beim Finanzamt an.')],
  facts=[('Du gehst selbst noch zur Schule', 'Fang eher unten an. Wer ein paar Klassen weiter ist und gute Noten im Fach hat, kann mit der Zeit mehr verlangen.'),
    ('Vorbereitung und Weg', 'Beides ist Arbeitszeit, die meist niemand bezahlt. Rechne sie in den Stundenlohn ein.'),
    ('Eine Lektion ist keine Stunde', 'Manche rechnen mit 45 Minuten. 20 pro Lektion sind 26,67 pro Stunde.'),
    ('Vor Prüfungen', 'Kurzfristige Termine und Prüfungsvorbereitung sind gute Gründe für einen höheren Lohn.')],
  factsTitle='Was den Lohn verändert', factsNote='', talk='So sprichst du über Geld',
  steps=['Nenn deinen Stundenlohn vor der ersten Stunde.', 'Klär, wie lange eine Stunde dauert und was bei Absagen gilt.', 'Schreib jeden Termin mit Beginn und Ende auf.', 'Schau den Lohn nach ein paar Monaten neu an.'],
  other='How much to charge for lawn mowing, dog walking and tutoring'),
'en': dict(slug='teen-job-rates.html', title='Teen job rates: lawn mowing, dog walking, tutoring',
  desc='How much should a teenager charge for mowing lawns, walking dogs or tutoring? Typical US rates for teens and for adults, and how to set your own price.',
  h1='How much should a teen charge?', lead='Most teens in the US ask for about $18 to $24 an hour, whether they mow lawns or tutor younger kids. Adults and pros charge more.',
  updated='Updated December 2026', try_='Calculate', calc='Work out your pay', calcText='Enter start, end and hourly rate. The calculator shows what you are owed.', calcName='Open the calculator',
  tables=[('Teens, per hour', 'USD', [('Mowing lawns', '$18–24', 20), ('Tutoring younger kids', '$18–20', 19)],
     f'Research by <a href="{TEEN}">Your Teen Magazine</a> from June 2023; we found no newer figures for teens.'),
    ('Adults and pros, per hour', 'USD', [('Mowing service', '$35–70', 50), ('Dog walker', '$29–38', 33), ('Tutor, high school subjects', '$24.22', 24.22)],
     f'Lawn care from <a href="{LAWN}">HomeAdvisor</a>, June 2026. Dog walks booked on Rover, collected by <a href="{PETS}">Pupline</a>, December 2026. The tutor figure is the average starting rate posted on <a href="{TUTOR}">Care.com</a>, September 2025.')],
  facts=[('Dog walks are often priced per walk', 'Half an hour costs $21.45 on average on Rover. Teens ask for anything from $10 to $30.'),
    ('Your own mower', 'Gas and equipment cost money. Ask for more if you bring them, and less if you use the customer’s.'),
    ('Price per lawn', 'Time yourself once. If a yard takes 45 minutes and you want $20 an hour, ask for $15.'),
    ('Regular customers', 'A slightly lower price for every week is often worth more than one well-paid job.')],
  factsTitle='What changes the rate', factsNote='', talk='How to talk about money',
  steps=['Say your price before you start.', 'Agree on what is included, such as raking, watering or homework help.', 'Write down when you start and finish.', 'Look at your rate again every season.'],
  other='Nachhilfe-Stundenlohn in der Schweiz und in Deutschland'),
}
