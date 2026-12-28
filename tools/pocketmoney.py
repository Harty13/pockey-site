"""Pocket money pages. Every figure was read at its source on 21 December 2026. Check them again once a year.
The English page (chores and extras, US, parents' survey) was read on 28 December 2026."""
BUDGET = 'https://lukb.ch/.dam/1b85dd51-31d5-48ce-b610-988cfa90b80f/LUKB-Sackgeld-Richtwerte-Budgetberatung-Schweiz.pdf'
BUDGET_INFO = 'https://www.budgetberatung.ch/sackgeld'
DJI = 'https://idw-online.de/de/news858310'
ROOSTER = 'https://roostermoney.com/pocket-money-index-hub/'
GREENLIGHT = 'https://greenlight.com/learning-center/earning/average-allowance-by-age-for-kids'
WELLS = 'https://stories.wf.com/your-money/allowance-for-kids/'
CONFUSED = 'https://www.confused.com/press/releases/2026/parents-give-children-four-hundred-and-three-pound-a-year-in-pocket-money'
week = lambda x: round(x * 52 / 12, 2)
CH = [(6, 12), (7, 16), (8, 20), (9, 30), (10, 35), (11, 40), (12, 50), (13, 60), (14, 70), (15, 80), (16, 90), (17, 100), (18, 110)]
UK = [(6, 2.69), (7, 2.79), (8, 2.88), (9, 3.07), (10, 3.27), (11, 3.56), (12, 4.01), (13, 4.50), (14, 5.10), (15, 5.66), (16, 6.68), (17, 7.95)]
# With chore payments and extras. The index's own text says 23.56 at 17, its table 22.56.
UK_ALL = [4.58, 4.77, 5.10, 5.52, 6.08, 7.30, 9.15, 11.50, 13.97, 16.34, 21.26, 22.56]
US = [(5, 6.18), (6, 6.44), (7, 6.79), (8, 7.22), (9, 7.86), (10, 8.53), (11, 9.35), (12, 10.37), (13, 11.59), (14, 13.13), (15, 15.26), (16, 17.89), (17, 21.47)]
CHORES = [('Mowing the lawn', 3.52), ('Cleaning the car', 3.36), ('Cleaning the windows', 1.65), ('Gardening', 1.38), ('Dusting', 1.22), ('Dog walking', 1.15), ('Cleaning the bathroom', 1.12), ('Mopping', 1.08), ('Vacuuming', 1.03), ('Polishing', .94)]
# Rows: label, amount shown, amount per month for the calculator (None: no button).
# A fifth entry makes a full-width table: its column heads, and the further cells of each row.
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
'en': dict(lang='en-GB', slug='pocket-money-by-age.html', modified='2026-12-28', title='Pocket money by age UK 2026: average per week and month',
  desc='How much pocket money do children get? UK averages per week and month from age 6 to 17, with and without chores. Plus what each chore pays and US allowance by age.',
  h1='How much pocket money do children get?', lead='In the UK, a 10-year-old gets £3.27 a week on average, about £14 a month. A 14-year-old gets £5.10 a week, about £22 a month. Chores and extras come on top.',
  updated='Updated December 2026', use='Tap an amount to use it in the calculator.',
  tables=[('Average pocket money by age in the UK', 'GBP', [(f'{a}', f'£{m:.2f}', week(m)) for a, m in UK],
     f'Averages from the <a href="{ROOSTER}">NatWest Rooster Money Pocket Money Index 2026</a>, from families that use its card, March 2025 to February 2026. The last column adds chore payments, gifts and rewards. The month is the weekly amount times 52, divided by 12.',
     (['Age', 'Per week', 'Per month', 'Per week with chores and extras'], [(f'£{week(m):.2f}', f'£{x:.2f}') for (_, m), x in zip(UK, UK_ALL)])),
    ('Allowance by age in the US, per week', 'USD', [(f'Age {a}', f'${m:.2f}', week(m)) for a, m in US],
     f'Averages for 2025 from <a href="{GREENLIGHT}">Greenlight</a>, from families that use its card. In a <a href="{WELLS}">Wells Fargo survey</a> of 1,500 parents, the average was much higher: $37.19 a week for ages 5 to 17.'),
    ('What chores pay, per job', 'GBP', [(a, f'£{m:.2f}', None) for a, m in CHORES],
     f'The ten best-paid chores in the same <a href="{ROOSTER}">index</a>. Making the bed, the chore done most often, pays £0.28.')],
  calcTitle='How long until I can afford it?', wish='What it costs', monthly='Pocket money per month', hours='Hours of paid work per month', rate='Hourly rate', currency='Currency',
  js=dict(locale='en-GB', without='With pocket money only', withJob='With paid work', one='1 month', many='{n} months', never='Nothing adds up yet'),
  factsTitle='Good to know', facts=[('What parents say', 'In a survey of 1,000 UK parents in summer 2026, the average was £7.75 a week. 38% give between £5 and £9.99.'),
    ('When to start', 'On average, children in that survey were 7 and a half when they first got pocket money.'),
    ('Tied to chores', '75% of the parents link at least some of the money to chores.'),
    ('Outdoor jobs pay more', 'Mowing the lawn earns about 12 times as much as making the bed.')],
  factsNote=f'The survey is by <a href="{CONFUSED}">Confused.com</a>, the chore figures are from the <a href="{ROOSTER}">Pocket Money Index</a>. These are averages, not recommendations.',
  talk='How to make saving work', steps=['Pay the same amount on the same day, without being asked.', 'Agree on one thing to save for and write down its price.', 'Split the money: some to spend now, some for the goal.', 'Want it sooner? Earn a little extra with babysitting, gardening or washing cars.'],
  other='Taschengeld nach Alter in der Schweiz und in Deutschland'),
}
