"""Texts of the babysitting receipt and invoice. The tax rules were read at their sources on 23 December 2026. Check them again once a year."""
IRS = 'https://www.irs.gov/credits-and-deductions/individuals/child-and-dependent-care-credit'
LK = 'https://www.lohnsteuer-kompakt.de/texte/2026/193/gezahlte_betreuungskosten'
AG = 'https://www.ag.ch/media/kanton-aargau/dfr/dokumente/steuern/natuerliche-personen/merkblaetter-zu-steuern-natuerliche-personen/kinderbetreuungskosten.pdf'
SZ = 'https://www.sz.ch/public/upload/assets/89683/Merkblatt_Abzug_fuer_Kinderdrittbetreuung.pdf?fp=3'
R = {
'en': dict(slug='babysitting-receipt.html', pdf='babysitting-receipt.pdf', size='8.5in 11in', ratio='216/279', cur='$', locale='en-US', rate0=20,
  title='Babysitting receipt and invoice: free printable template',
  desc='Fill in hours and hourly rate, and the babysitting receipt or invoice adds itself up. Print it or save it as a PDF. Free for sitters, nannies and parents, no sign-up.',
  h1='Babysitting receipt and invoice', lead='Enter the hours and the hourly rate. The sheet does the math, and you print it or save it as a PDF.',
  fieldsTitle='Fill in', kind='Type', receipt='Receipt', invoice='Invoice', fromName='Sitter', fromAddress='Address of the sitter', address='Address', toName='Parents', kids='Children', number='Number', currency='Currency',
  jobs='Jobs', date='Date', what='What', whatV='Babysitting', hours='Hours', rate='Hourly rate', amount='Amount', add='Add another day', remove='Remove', total='Total',
  paidBy='Paid by', payTo='Pay to', payReceipt='Cash', payInvoice='', issued='Date', sign='Signature of the sitter',
  printText='Print or save as PDF', blank='Download the blank PDF', private='What you type stays on your device.',
  footTitle='Never write down hours again', foot='The free iPhone app Pockey times the job and adds up the pay. No iPhone? pockeyapp.com',
  howTitle='How to use it', how=['Use an invoice to ask for money and a receipt to confirm that you got it.', 'Write one line per day. Turn minutes into hours: 30 minutes is 0.5 and 45 minutes is 0.75.', 'Sign the receipt and give it to the parents. Keep a copy.', 'Parents: keep the receipts with your tax records.'],
  tipTitle='Parents: the tax credit', tip=f'If you pay for care so that you can work, you may be able to claim the child and dependent care credit. The <a href="{IRS}">IRS</a> asks for the name, address and taxpayer number of the sitter, which you can request with Form W-10. A sitter for a dinner out normally does not count. This is general information, not tax advice.'),
'de': dict(slug='babysitter-quittung.html', pdf='babysitter-quittung.pdf', size='210mm 297mm', ratio='210/297', cur='€', locale='de-DE', rate0=15,
  title='Babysitter-Quittung und Rechnung: Vorlage zum Ausdrucken, gratis',
  desc='Stunden und Stundenlohn eingeben, die Quittung oder Rechnung rechnet sich selbst zusammen. Ausdrucken oder als PDF sichern. Gratis für Babysitter, Nannys und Eltern, ohne Anmeldung.',
  h1='Quittung und Rechnung fürs Babysitten', lead='Gib Stunden und Stundenlohn ein. Das Blatt rechnet zusammen, und du druckst es aus oder sicherst es als PDF.',
  fieldsTitle='Ausfüllen', kind='Art', receipt='Quittung', invoice='Rechnung', fromName='Babysitter', fromAddress='Adresse des Babysitters', address='Adresse', toName='Eltern', kids='Kinder', number='Nummer', currency='Währung',
  jobs='Einsätze', date='Datum', what='Was', whatV='Babysitten', hours='Stunden', rate='Stundenlohn', amount='Betrag', add='Weiteren Tag hinzufügen', remove='Entfernen', total='Total',
  paidBy='Bezahlt mit', payTo='Zahlbar an', payReceipt='Bar', payInvoice='', issued='Datum', sign='Unterschrift des Babysitters',
  printText='Drucken oder als PDF sichern', blank='Leere Vorlage als PDF laden', private='Was du eingibst, bleibt auf deinem Gerät.',
  footTitle='Nie mehr Stunden aufschreiben', foot='Die Gratis-App Pockey für iPhone stoppt die Zeit und zählt den Lohn zusammen. Ohne iPhone: pockeyapp.com',
  howTitle='So geht es', how=['Mit einer Rechnung bittest du um das Geld, mit einer Quittung bestätigst du, dass du es bekommen hast.', 'Schreib eine Zeile pro Tag. 30 Minuten sind 0,5 Stunden, 45 Minuten sind 0,75.', 'Unterschreib die Quittung, gib sie den Eltern und behalte eine Kopie.', 'Eltern: Bewahrt die Belege für die Steuererklärung auf.'],
  tipTitle='Eltern: Was die Steuer verlangt', tip=f'<strong>Deutschland:</strong> 80 Prozent der Kosten sind abziehbar, höchstens 4800 Euro pro Kind unter 14 und Jahr. Nötig sind eine Rechnung und eine Überweisung, <a href="{LK}">Barzahlung und Quittung reichen nicht</a>.<br><br><strong>Schweiz:</strong> Abziehbar ist Betreuung, die ihr wegen Arbeit oder Ausbildung braucht, bis zum 14. Geburtstag des Kindes. Verlangt werden Belege wie <a href="{SZ}">Quittungen, Rechnungen oder Lohnausweise</a>. Die Kantone haben eigene Regeln: Im <a href="{AG}">Aargau</a> muss der Babysitter mindestens 16 sein.<br><br>Das ist eine allgemeine Information, keine Steuerberatung.'),
}
