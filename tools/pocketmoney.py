"""Pocket money pages. Every figure was read at its source on 21 December 2026. Check them again once a year."""
BUDGET = 'https://lukb.ch/.dam/1b85dd51-31d5-48ce-b610-988cfa90b80f/LUKB-Sackgeld-Richtwerte-Budgetberatung-Schweiz.pdf'
BUDGET_INFO = 'https://www.budgetberatung.ch/sackgeld'
DJI = 'https://idw-online.de/de/news858310'
ROOSTER = 'https://roostermoney.com/pocket-money-index-hub/'
week = lambda x: round(x * 52 / 12, 2)
CH = [(6, 12), (7, 16), (8, 20), (9, 30), (10, 35), (11, 40), (12, 50), (13, 60), (14, 70), (15, 80), (16, 90), (17, 100), (18, 110)]
UK = [(6, 2.69), (7, 2.79), (8, 2.88), (9, 3.07), (10, 3.27), (11, 3.56), (12, 4.01), (13, 4.50), (14, 5.10), (15, 5.66), (16, 6.68), (17, 7.95)]
CHORES = [('Mowing the lawn', 3.52), ('Cleaning the car', 3.36), ('Cleaning the windows', 1.65), ('Gardening', 1.38), ('Dusting', 1.22), ('Dog walking', 1.15), ('Cleaning the bathroom', 1.12), ('Mopping', 1.08), ('Vacuuming', 1.03), ('Polishing', .94)]
# Rows: label, amount shown, amount per month for the calculator (None: no button)
M = {
'de': dict(lang='de', slug='taschengeld-tabelle.html', title='Taschengeld-Tabelle 2026: Sackgeld nach Alter, Schweiz und Deutschland',
  desc='Wie viel Taschengeld ist angemessen? Die Richtwerte der Budgetberatung Schweiz und des Deutschen Jugendinstituts nach Alter, mit Rechner: Wie lange spare ich auf meinen Wunsch?',
  h1='Wie viel Taschengeld in welchem Alter?', lead='In der Schweiz sind für ein Kind mit 10 Jahren 35 Franken im Monat empfohlen, mit 14 sind es 70. In Deutschland sind es 15 bis 25 Euro und 25 bis 45 Euro.',
  updated='Stand: Dezember 2026', use='Tipp auf einen Betrag und rechne damit weiter.',
  tables=[('Sackgeld Schweiz, pro Monat', 'CHF', [(f'{a} Jahre', f'{m} Franken', m) for a, m in CH],
     f'Frei verfügbarer Betrag nach den <a href="{BUDGET}">Richtwerten der Budgetberatung Schweiz 2025/2026</a>. Für Kinder von 6 bis 8 Jahren empfiehlt sie wöchentliche Auszahlung, das sind 3, 4 und 5 Franken.'),
    ('Taschengeld Deutschland', 'EUR', [('unter 6 Jahre', '1–2 Euro/Woche', week(1.5)), ('6–7 Jahre', '2–3 Euro/Woche', week(2.5)), ('8–9 Jahre', '3–4 Euro/Woche', week(3.5)), ('10–11 Jahre', '15–25 Euro/Monat', 20), ('12–13 Jahre', '20–30 Euro/Monat', 25), ('14–15 Jahre', '25–45 Euro/Monat', 35), ('16–17 Jahre', '40–60 Euro/Monat', 50), ('ab 18', '55–75 Euro/Monat', 65)],
     f'Empfehlung des <a href="{DJI}">Deutschen Jugendinstituts</a>. Der Rechner nimmt die Mitte der Spanne.')],
  calcTitle='Wie lange spare ich darauf?', wish='Mein Wunsch kostet', monthly='Taschengeld im Monat', hours='Stunden Nebenjob im Monat', rate='Stundenlohn', currency='Währung',
  js=dict(locale='de-CH', without='Nur mit Taschengeld', withJob='Mit Nebenjob', one='1 Monat', many='{n} Monate', never='So kommt nichts zusammen'),
  factsTitle='Gut zu wissen', facts=[('Mithilfe im Haushalt', 'Die Budgetberatung Schweiz rät, das Sackgeld davon zu trennen. Für grössere Arbeiten wie Rasenmähen oder Autowaschen können Eltern einen Bonus zahlen.'),
    ('Eigenes Geld', 'Was Kinder bei Nachbarn oder mit einem Ferienjob verdienen, soll nicht mit dem Sackgeld verrechnet werden.'),
    ('Kleider, Handy, Fahrten', 'Das ist in den Schweizer Beträgen nicht enthalten. Wenn Jugendliche es selbst bezahlen, kommt dafür Geld dazu.')],
  factsNote=f'Nach der <a href="{BUDGET_INFO}">Budgetberatung Schweiz</a>. Alle Werte sind Empfehlungen, jede Familie entscheidet selbst.',
  talk='So klappt es mit dem Sparen', steps=['Zahlt das Taschengeld regelmässig und ohne Nachfragen aus.', 'Legt einen Wunsch und seinen Preis fest.', 'Teilt das Geld auf: ein Teil zum Ausgeben, ein Teil für den Wunsch.', 'Wer mehr will, verdient etwas dazu, zum Beispiel mit Babysitten oder Gartenarbeit.'],
  other='Pocket money by age in the UK'),
'en': dict(lang='en-GB', slug='pocket-money-by-age.html', title='Average pocket money by age UK 2026, and what chores pay',
  desc='How much pocket money do children get in the UK? Weekly averages from age 6 to 17, what parents pay per chore, and a calculator that shows how long it takes to save up.',
  h1='How much pocket money do children get?', lead='In the UK, a 10-year-old gets £3.27 a week on average and a 14-year-old £5.10. Chores and extras bring the average across all ages to £9.74.',
  updated='Updated December 2026', use='Tap an amount to use it in the calculator.',
  tables=[('Regular pocket money per week', 'GBP', [(f'Age {a}', f'£{m:.2f}', week(m)) for a, m in UK],
     f'UK averages from the <a href="{ROOSTER}">NatWest Rooster Money Pocket Money Index 2026</a>, without chores and extras. They come from families that use its card, March 2025 to February 2026.'),
    ('What chores pay, per job', 'GBP', [(a, f'£{m:.2f}', None) for a, m in CHORES],
     f'The ten best-paid chores in the same <a href="{ROOSTER}">index</a>. Making the bed, the chore done most often, pays £0.28.')],
  calcTitle='How long until I can afford it?', wish='What it costs', monthly='Pocket money per month', hours='Hours of paid work per month', rate='Hourly rate', currency='Currency',
  js=dict(locale='en-GB', without='With pocket money only', withJob='With paid work', one='1 month', many='{n} months', never='Nothing adds up yet'),
  factsTitle='Good to know', facts=[('Regular or not', 'Only 27.4% of the families in the index have set up a regular amount.'),
    ('Tied to chores', 'Of those with a fixed routine, 34.8% pay only once the chores are done.'),
    ('Outdoor jobs pay more', 'Mowing the lawn earns about 12 times as much as making the bed.')],
  factsNote=f'From the <a href="{ROOSTER}">Pocket Money Index 2026</a>. These are averages, not recommendations.',
  talk='How to make saving work', steps=['Pay the same amount on the same day, without being asked.', 'Agree on one thing to save for and write down its price.', 'Split the money: some to spend now, some for the goal.', 'Want it sooner? Earn a little extra with babysitting, gardening or washing cars.'],
  other='Taschengeld nach Alter in der Schweiz und in Deutschland'),
}
