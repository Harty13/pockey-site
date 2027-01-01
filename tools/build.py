#!/usr/bin/env python3
"""Builds the home pages, the web timer pages, the pay calculators, the rate guides and the sitemap. Run: python3 tools/build.py"""
import datetime, html, json, pathlib, re, subprocess
from calcs import C
from guides import G, G2
from pocketmoney import M
from homes import H
from jobs import S, J
from printables import CH, PL
import printables_more, receipts_more
from receipts import R
from track import T
CH.update(printables_more.CH); PL.update(printables_more.PL); R.update(receipts_more.R)
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://pockeyapp.com/'
P = {
'en': dict(slug='hourly-wage-timer.html', locale='en-US', cur='USD', r=15, home='index.html',
  title='Hourly Wage Timer: watch your earnings grow live', desc='Free online timer for babysitting, tutoring and side jobs. Enter your hourly rate, press start and see what you earn every second. No account.',
  h1='Hourly wage timer', lead='Enter your hourly rate, press start and see what you earn, second by second. Free, no account.',
  job='Job', rate='Hourly rate', currency='Currency', minutes='Minutes', stopwatch='Stopwatch', timer='Timer', save='Save job', today='Today', goal='Savings goal', goalName='Saving for', goalAmount='Amount', jobs='My jobs', empty='Saved jobs appear here.',
  js=dict(cats=['Babysitting','Tutoring','Gardening','Dog walking','Cleaning'], start='Start', pause='Pause', resume='Resume', reached='Goal reached 🎉', noGoal='Set a savings goal:', paid='Paid', unpaid='Not paid', **{'del':'Delete'}, delAsk='Delete this job?'),
  appTitle='Take it with you on your iPhone', appText='The free app Pockey shows your running job on the Lock Screen and tells you when the timer ends.', appCta='Get it on the App Store',
  q1='How are the earnings calculated?', a1='Working time in hours times your hourly rate. 2 hours 30 minutes at 15 per hour is 2.5 × 15 = 37.50.',
  q2='Does it keep counting if I close the page?', a2='Yes. The start time is saved in your browser. Open the page again and the clock shows the right time and amount.',
  q3='Where are my jobs stored?', a3='Only in this browser, on this device. Nothing is sent to us. If you clear your browser data, the jobs are gone.',
  about='About Pockey', privacy='Privacy'),
'de': dict(slug='stundenlohn-timer.html', locale='de-CH', cur='EUR', r=15, home='de.html',
  title='Stundenlohn-Timer: Sieh live, was du verdienst', desc='Gratis Online-Timer für Babysitten, Nachhilfe und Nebenjobs. Stundenlohn eingeben, starten und jede Sekunde sehen, was du verdienst. Ohne Konto.',
  h1='Stundenlohn-Timer', lead='Gib deinen Stundenlohn ein, drück auf Start und sieh jede Sekunde, was du verdienst. Gratis und ohne Konto.',
  job='Job', rate='Stundenlohn', currency='Währung', minutes='Minuten', stopwatch='Stoppuhr', timer='Timer', save='Job speichern', today='Heute', goal='Sparziel', goalName='Ich spare für', goalAmount='Betrag', jobs='Meine Jobs', empty='Hier erscheinen deine gespeicherten Jobs.',
  js=dict(cats=['Babysitten','Nachhilfe','Gartenarbeit','Hund ausführen','Putzen'], start='Start', pause='Pause', resume='Weiter', reached='Ziel erreicht 🎉', noGoal='Setz dir ein Sparziel:', paid='Bezahlt', unpaid='Nicht bezahlt', **{'del':'Löschen'}, delAsk='Diesen Job löschen?'),
  appTitle='Nimm den Timer auf dem iPhone mit', appText='Die Gratis-App Pockey zeigt deinen laufenden Job auf dem Sperrbildschirm und meldet sich, wenn der Timer endet.', appCta='Im App Store laden',
  q1='Wie wird der Verdienst berechnet?', a1='Arbeitszeit in Stunden mal Stundenlohn. 2 Stunden 30 Minuten zu 15 pro Stunde sind 2,5 × 15 = 37,50.',
  q2='Zählt der Timer weiter, wenn ich die Seite schliesse?', a2='Ja. Die Startzeit ist in deinem Browser gespeichert. Öffne die Seite wieder, und Zeit und Betrag stimmen.',
  q3='Wo sind meine Jobs gespeichert?', a3='Nur in diesem Browser auf diesem Gerät. Es wird nichts an uns gesendet. Wenn du die Browserdaten löschst, sind die Jobs weg.',
  about='Über Pockey', privacy='Datenschutz (Englisch)'),
'fr': dict(slug='minuteur-tarif-horaire.html', locale='fr-FR', cur='EUR', r=12, home='fr.html',
  title='Minuteur de tarif horaire : tes gains en direct', desc='Minuteur en ligne gratuit pour le babysitting, les cours et les petits jobs. Entre ton tarif horaire et vois tes gains chaque seconde. Sans compte.',
  h1='Minuteur de tarif horaire', lead='Entre ton tarif horaire, appuie sur Démarrer et vois tes gains seconde par seconde. Gratuit, sans compte.',
  job='Job', rate='Tarif horaire', currency='Devise', minutes='Minutes', stopwatch='Chronomètre', timer='Minuteur', save='Enregistrer', today='Aujourd’hui', goal='Objectif', goalName='J’économise pour', goalAmount='Montant', jobs='Mes jobs', empty='Tes jobs enregistrés s’affichent ici.',
  js=dict(cats=['Babysitting','Cours particuliers','Jardinage','Promener un chien','Ménage'], start='Démarrer', pause='Pause', resume='Reprendre', reached='Objectif atteint 🎉', noGoal='Fixe-toi un objectif :', paid='Payé', unpaid='Pas payé', **{'del':'Supprimer'}, delAsk='Supprimer ce job ?'),
  appTitle='Emporte-le sur ton iPhone', appText='L’app gratuite Pockey affiche ton job en cours sur l’écran verrouillé et te prévient quand le minuteur se termine.', appCta='Télécharger sur l’App Store',
  q1='Comment les gains sont-ils calculés ?', a1='Le temps de travail en heures multiplié par le tarif horaire. 2 h 30 à 12 de l’heure : 2,5 × 12 = 30.',
  q2='Le temps continue-t-il si je ferme la page ?', a2='Oui. L’heure de départ est enregistrée dans ton navigateur. Rouvre la page : le temps et le montant sont justes.',
  q3='Où sont enregistrés mes jobs ?', a3='Seulement dans ce navigateur, sur cet appareil. Rien ne nous est envoyé. Si tu effaces les données du navigateur, les jobs disparaissent.',
  about='À propos de Pockey', privacy='Confidentialité (anglais)'),
'it': dict(slug='timer-paga-oraria.html', locale='it-IT', cur='EUR', r=10, home='it.html',
  title='Timer paga oraria: guarda i tuoi guadagni in diretta', desc='Timer online gratuito per babysitter, ripetizioni e lavoretti. Inserisci la paga oraria e guarda quanto guadagni ogni secondo. Senza account.',
  h1='Timer paga oraria', lead='Inserisci la tua paga oraria, premi Avvia e guarda quanto guadagni, secondo per secondo. Gratis, senza account.',
  job='Lavoro', rate='Paga oraria', currency='Valuta', minutes='Minuti', stopwatch='Cronometro', timer='Timer', save='Salva lavoro', today='Oggi', goal='Obiettivo', goalName='Risparmio per', goalAmount='Importo', jobs='I miei lavori', empty='Qui compaiono i lavori salvati.',
  js=dict(cats=['Babysitting','Ripetizioni','Giardinaggio','Dog sitting','Pulizie'], start='Avvia', pause='Pausa', resume='Riprendi', reached='Obiettivo raggiunto 🎉', noGoal='Scegli un obiettivo:', paid='Pagato', unpaid='Non pagato', **{'del':'Elimina'}, delAsk='Eliminare questo lavoro?'),
  appTitle='Portalo con te su iPhone', appText='L’app gratuita Pockey mostra il lavoro in corso sulla schermata di blocco e ti avvisa quando il timer finisce.', appCta='Scarica dall’App Store',
  q1='Come si calcola il guadagno?', a1='Tempo di lavoro in ore per la paga oraria. 2 ore e 30 minuti a 10 all’ora sono 2,5 × 10 = 25.',
  q2='Il tempo continua se chiudo la pagina?', a2='Sì. L’ora di inizio è salvata nel browser. Riapri la pagina e tempo e importo sono corretti.',
  q3='Dove sono salvati i miei lavori?', a3='Solo in questo browser, su questo dispositivo. Non ci viene inviato nulla. Se cancelli i dati del browser, i lavori spariscono.',
  about='Informazioni su Pockey', privacy='Privacy (inglese)'),
'es': dict(slug='temporizador-tarifa-por-hora.html', locale='es-ES', cur='EUR', r=10, home='es.html',
  title='Temporizador de tarifa por hora: mira lo que ganas', desc='Temporizador online gratis para canguros, clases y trabajitos. Escribe tu tarifa por hora y mira lo que ganas cada segundo. Sin cuenta.',
  h1='Temporizador de tarifa por hora', lead='Escribe tu tarifa por hora, pulsa Empezar y mira lo que ganas segundo a segundo. Gratis y sin cuenta.',
  job='Trabajo', rate='Tarifa por hora', currency='Moneda', minutes='Minutos', stopwatch='Cronómetro', timer='Temporizador', save='Guardar trabajo', today='Hoy', goal='Meta de ahorro', goalName='Ahorro para', goalAmount='Importe', jobs='Mis trabajos', empty='Aquí aparecen tus trabajos guardados.',
  js=dict(cats=['Canguro','Clases particulares','Jardinería','Pasear perros','Limpieza'], start='Empezar', pause='Pausa', resume='Seguir', reached='Meta alcanzada 🎉', noGoal='Ponte una meta de ahorro:', paid='Pagado', unpaid='No pagado', **{'del':'Borrar'}, delAsk='¿Borrar este trabajo?'),
  appTitle='Llévalo en tu iPhone', appText='La app gratuita Pockey muestra tu trabajo en curso en la pantalla bloqueada y te avisa cuando termina el temporizador.', appCta='Descargar en el App Store',
  q1='¿Cómo se calcula lo que gano?', a1='Horas trabajadas por tarifa. 2 horas y 30 minutos a 10 por hora son 2,5 × 10 = 25.',
  q2='¿Sigue contando si cierro la página?', a2='Sí. La hora de inicio se guarda en tu navegador. Vuelve a abrir la página y el tiempo y el importe serán correctos.',
  q3='¿Dónde se guardan mis trabajos?', a3='Solo en este navegador y en este dispositivo. No se nos envía nada. Si borras los datos del navegador, los trabajos desaparecen.',
  about='Sobre Pockey', privacy='Privacidad (inglés)'),
'nl': dict(slug='uurloon-timer.html', locale='nl-NL', cur='EUR', r=8, home='nl.html',
  title='Uurloon-timer: zie live wat je verdient', desc='Gratis online timer voor oppassen, bijles en bijbaantjes. Vul je uurloon in en zie elke seconde wat je verdient. Zonder account.',
  h1='Uurloon-timer', lead='Vul je uurloon in, druk op Start en zie elke seconde wat je verdient. Gratis en zonder account.',
  job='Klus', rate='Uurloon', currency='Valuta', minutes='Minuten', stopwatch='Stopwatch', timer='Timer', save='Klus opslaan', today='Vandaag', goal='Spaardoel', goalName='Ik spaar voor', goalAmount='Bedrag', jobs='Mijn klussen', empty='Hier verschijnen je opgeslagen klussen.',
  js=dict(cats=['Oppassen','Bijles','Tuinieren','Hond uitlaten','Schoonmaken'], start='Start', pause='Pauze', resume='Verder', reached='Doel bereikt 🎉', noGoal='Stel een spaardoel in:', paid='Betaald', unpaid='Niet betaald', **{'del':'Wissen'}, delAsk='Deze klus wissen?'),
  appTitle='Neem hem mee op je iPhone', appText='De gratis app Pockey toont je lopende klus op het toegangsscherm en laat weten wanneer de timer afloopt.', appCta='Download in de App Store',
  q1='Hoe worden de verdiensten berekend?', a1='Werktijd in uren keer je uurloon. 2 uur en 30 minuten voor 8 per uur is 2,5 × 8 = 20.',
  q2='Telt de timer door als ik de pagina sluit?', a2='Ja. De starttijd is opgeslagen in je browser. Open de pagina opnieuw en tijd en bedrag kloppen.',
  q3='Waar worden mijn klussen bewaard?', a3='Alleen in deze browser op dit apparaat. Er wordt niets naar ons gestuurd. Wis je de browsergegevens, dan zijn de klussen weg.',
  about='Over Pockey', privacy='Privacy (Engels)'),
'pt-BR': dict(slug='timer-valor-por-hora.html', locale='pt-BR', cur='BRL', r=25, home='pt.html',
  title='Timer de valor por hora: veja seus ganhos ao vivo', desc='Timer online grátis para babás, aulas e bicos. Digite seu valor por hora e veja quanto você ganha a cada segundo. Sem conta.',
  h1='Timer de valor por hora', lead='Digite seu valor por hora, toque em Iniciar e veja quanto você ganha, segundo a segundo. Grátis e sem conta.',
  job='Trabalho', rate='Valor por hora', currency='Moeda', minutes='Minutos', stopwatch='Cronômetro', timer='Timer', save='Salvar trabalho', today='Hoje', goal='Meta', goalName='Economizo para', goalAmount='Valor', jobs='Meus trabalhos', empty='Seus trabalhos salvos aparecem aqui.',
  js=dict(cats=['Babá','Aulas particulares','Jardinagem','Passear com cães','Limpeza'], start='Iniciar', pause='Pausar', resume='Continuar', reached='Meta alcançada 🎉', noGoal='Defina uma meta:', paid='Pago', unpaid='Não pago', **{'del':'Apagar'}, delAsk='Apagar este trabalho?'),
  appTitle='Leve no seu iPhone', appText='O app grátis Pockey mostra seu trabalho em andamento na tela bloqueada e avisa quando o timer termina.', appCta='Baixar na App Store',
  q1='Como os ganhos são calculados?', a1='Tempo de trabalho em horas vezes o valor por hora. 2 horas e 30 minutos a 25 por hora são 2,5 × 25 = 62,50.',
  q2='O tempo continua se eu fechar a página?', a2='Sim. A hora de início fica salva no navegador. Abra a página de novo e o tempo e o valor estarão certos.',
  q3='Onde meus trabalhos ficam salvos?', a3='Só neste navegador, neste aparelho. Nada é enviado para nós. Se você limpar os dados do navegador, os trabalhos somem.',
  about='Sobre o Pockey', privacy='Privacidade (inglês)'),
}
NAMES = {'en':'English','de':'Deutsch','fr':'Français','it':'Italiano','es':'Español','nl':'Nederlands','pt-BR':'Português'}

def alternates(files):
    rows = [f'<link rel="alternate" hreflang="{l}" href="{BASE}{"" if f == "index.html" else f}">' for l, f in files.items()]
    return '\n'.join(rows + [rows[0].replace('hreflang="en"', 'hreflang="x-default"')])

def languages(files, current):
    return ' · '.join(f'<a href="{f}" hreflang="{l}" lang="{l}">{NAMES[l]}</a>' for l, f in files.items() if l != current)

def render(name, values, out, change=lambda t: t):
    t = change((ROOT / 'tools' / name).read_text())
    # The preview picture for shared links, made by tools/og.js.
    values = dict(values, og={'pt': 'pt-BR'}.get(values['lang'][:2], values['lang'][:2]))
    for k, v in values.items(): t = t.replace('{{' + k + '}}', v)
    assert '{{' not in t, (out, t[t.index('{{'):][:40])
    # One address for the home page, or Google sees two pages with the same content.
    (ROOT / out).write_text(t.replace('href="index.html"', 'href="./"'))

def build_timers():
    files = {l: p['slug'] for l, p in P.items()}
    for l, p in P.items():
        js = dict(p['js'], locale=p['locale'], cur=p['cur'], rate=p['r'], goal=p['goal'], title=p['title'])
        ld = {'@context':'https://schema.org','@type':'WebApplication','name':p['h1'],'url':BASE+p['slug'],'description':p['desc'],'inLanguage':l,'applicationCategory':'UtilitiesApplication','operatingSystem':'Any','offers':{'@type':'Offer','price':'0','priceCurrency':p['cur']}}
        links = [f'<a href="{p["home"]}">{p["about"]}</a>'] + [f'<a href="{C[l]["slug"]}">{C[l]["h1"]}</a>'] + [f'<a href="privacy.html">{p["privacy"]}</a>']
        v = {k: html.escape(x) for k, x in p.items() if isinstance(x, str)}
        v.update(lang=l, base=BASE, alternates=alternates(files), jsonld=json.dumps(ld, ensure_ascii=False), js=json.dumps(js, ensure_ascii=False), footer=' · '.join(links) + '<br>' + languages(files, l))
        render('timer.template.html', v, p['slug'])

def fair_rates(l, c):
    """The rates of the guide inside the calculator, where there is a guide."""
    if l not in G: return ''
    esc = html.escape
    lists = G[l]['tables'][:1] if l == 'en' else G[l]['tables']
    rows = ''.join(f'<li><span>{esc(a)}</span><strong>{esc(b)}</strong><a href="{c["slug"]}?rate={r}&amp;cur={cur}" rel="nofollow" aria-label="{esc(c["fairUse"])}: {esc(a)}, {esc(b)}">{esc(c["fairUse"])}</a></li>' for _, cur, rs, _ in lists for a, b, r in rs)
    notes = ' '.join(note for *_, note in lists)
    return f'<section class="card fair"><h2>{esc(c["fairTitle"])}</h2><p>{esc(c["fair"])}</p><ul class="rates">{rows}</ul><p class="note">{notes}</p><p class="note"><a href="{G[l]["slug"]}">{esc(c["fairMore"])}</a></p></section>\n'

def build_calcs():
    files = {l: c['slug'] for l, c in C.items()}
    for l, c in C.items():
        p = P[l]
        js = dict(c['js'], locale=p['locale'], cur=p['cur'], rate=c['rate0'], cats=p['js']['cats'])
        ld = {'@context':'https://schema.org','@type':'WebApplication','name':c['h1'],'url':BASE+c['slug'],'description':c['desc'],'inLanguage':l,'applicationCategory':'FinanceApplication','operatingSystem':'Any','offers':{'@type':'Offer','price':'0','priceCurrency':p['cur']}}
        rows = '<tr><th scope="col">' + html.escape(p['rate']) + '</th>' + ''.join(f'<th scope="col">{n} {c["hour"]}</th>' for n in range(2, 6)) + '</tr>'
        rows += ''.join(f'<tr><td>{r}</td>' + ''.join(f'<td>{r * n}</td>' for n in range(2, 6)) + '</tr>' for r in c['rates'])
        links = guide_link(l) + [(p['slug'], p['h1']), (p['home'], p['about']), ('privacy.html', p['privacy'])]
        v = {k: html.escape(p[k]) for k in ('job', 'rate', 'currency', 'appCta')}
        v.update({k: html.escape(x) for k, x in c.items() if isinstance(x, str)})
        v.update(lang=l, base=BASE, timer=p['slug'], alternates=alternates(files), jsonld=json.dumps(ld, ensure_ascii=False), js=json.dumps(js, ensure_ascii=False),
                 tableRows=f'<table>{rows}</table>', fair=fair_rates(l, c), steps=''.join(f'<li>{html.escape(x)}</li>' for x in c['steps']),
                 footer=' · '.join(f'<a href="{a}">{html.escape(b)}</a>' for a, b in links) + '<br>' + languages(files, l))
        render('calc.template.html', v, c['slug'])

def guide_link(l):
    return [(x[l]['slug'], x[l]['h1']) for x in (T, G, G2, M, S, R, CH, PL) if l in x] + ([(J['slug'], J['h1'])] if l == 'de' else [])

def build_guides(G, more):
    esc = html.escape
    for l, g in G.items():
        p, c = P[l], C[l]
        other = next(x for x in G if x != l)
        ld = {'@context':'https://schema.org','@type':'Article','headline':g['h1'],'description':g['desc'],'inLanguage':l,'url':BASE+g['slug'],'dateModified':'2026-12-26','image':BASE+'icon.png','author':{'@type':'Organization','name':'Pockey','url':BASE}}
        tables = ''
        for name, cur, rows, note in g['tables']:
            items = ''.join(f'<li><span>{esc(a)}</span><strong>{esc(b)}</strong><a href="{c["slug"]}?rate={r}&amp;cur={cur}" rel="nofollow" aria-label="{esc(g["try_"])}: {esc(a)}, {esc(b)}">{esc(g["try_"])}</a></li>' for a, b, r in rows)
            tables += f'<section class="card"><h2>{esc(name)}</h2><ul class="rates">{items}</ul><p class="note">{note}</p></section>'
        links = [(T[l]['slug'], T[l]['h1']), (more[l]['slug'], more[l]['h1']), (c['slug'], c['h1']), (M[l]['slug'], M[l]['h1']), (CH[l]['slug'], CH[l]['h1']), (PL[l]['slug'], PL[l]['h1']), (p['slug'], p['h1']), (p['home'], p['about']), ('privacy.html', p['privacy'])]
        v = {k: esc(x) for k, x in g.items() if isinstance(x, str)}
        v.update(lang=l, base=BASE, alternates='', jsonld=json.dumps(ld, ensure_ascii=False), tables=tables, calcSlug=c['slug'], calcName=esc(g.get('calcName', c['h1'])),
                 facts=''.join(f'<dt>{esc(a)}</dt><dd>{esc(b)}</dd>' for a, b in g['facts']), steps=''.join(f'<li>{esc(x)}</li>' for x in g['steps']),
                 factsNoteHtml=f'<p class="note">{esc(g["factsNote"])}</p>' if g['factsNote'] else '', appTitle=esc(c['appTitle']), appText=esc(c['appText']), appCta=esc(p['appCta']),
                 footer=' · '.join(f'<a href="{a}">{esc(b)}</a>' for a, b in links) + f'<br><a href="{G[other]["slug"]}" hreflang="{other}" lang="{other}">{esc(g["other"])}</a>')
        render('guide.template.html', v, g['slug'])

def build_pocketmoney():
    """Same page frame as the rate guides, with a savings calculator in place of the link to the pay calculator."""
    esc = html.escape
    part = (ROOT / 'tools' / 'pocketmoney.part.html').read_text()
    css = '''  .ages { list-style:none; margin:6px 0 14px; } .ages li { border-top:1px solid var(--line); } .ages li:first-child { border:0; } .hint { margin-top:-6px; }
  .ages button, .ages div { display:flex; width:100%; justify-content:space-between; align-items:center; gap:12px; min-height:44px; padding:8px 10px; text-align:left; font-weight:500; background:none; border-radius:10px; } .ages button:hover { background:rgba(255,255,255,.14); } .ages strong { white-space:nowrap; font-variant-numeric:tabular-nums; }
  .two { align-items:start; } .money-table th,.money-table td { padding-top:6px; padding-bottom:6px; } .money-table tr:first-child th { vertical-align:bottom; font-size:15px; line-height:1.3; } .money-table button { padding:8px 12px; margin-right:-12px; min-height:44px; font-variant-numeric:tabular-nums; } .money-table th:nth-child(n+3),.money-table td:nth-child(n+3) { padding-left:14px; }
  .save { margin-top:16px; scroll-margin-top:16px; } .save-grid { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:24px; align-items:center; } @media (max-width:760px) { .save-grid { grid-template-columns:minmax(0,1fr); } }
  .answers div { padding:14px 0; } .answers div + div { border-top:1px solid var(--line); } .answers dt { font-weight:500; } .answers dd { font-size:34px; font-weight:700; line-height:1.15; margin:0; }
</style>'''
    def change(t):
        a = t.index('  <div class="card app">\n    <div><h2>{{calc}}'); b = t.index('  <div class="two">\n    <section class="card"><h2>{{factsTitle}}')
        t = t[:a] + t[b:]
        i = t.index('  <div class="two">{{tables}}</div>\n') + len('  <div class="two">{{tables}}</div>\n')
        return (t[:i] + part + t[i:]).replace('</style>', css, 1)
    for l, m in M.items():
        p, c = P[l], C[l]
        other = next(x for x in M if x != l)
        ld = {'@context':'https://schema.org','@type':'Article','headline':m['h1'],'description':m['desc'],'inLanguage':m['lang'],'url':BASE+m['slug'],'dateModified':m.get('modified', '2026-12-21'),'image':BASE+'icon.png','author':{'@type':'Organization','name':'Pockey','url':BASE}}
        tables = ''
        for name, cur, rows, note, *more in m['tables']:
            if more:
                heads, cells = more[0]
                body = ''.join(f'<tr><th scope="row">{esc(a)}</th><td><button type="button" data-m="{x:g}" data-cur="{cur}">{esc(b)}</button></td>' + ''.join(f'<td>{esc(y)}</td>' for y in extra) + '</tr>' for (a, b, x), extra in zip(rows, cells))
                tables += f'<section class="card wide"><h2>{esc(name)}</h2><p class="note hint">{esc(m["use"])}</p><table class="money-table"><tr>' + ''.join(f'<th scope="col">{esc(h)}</th>' for h in heads) + f'</tr>{body}</table><p class="note">{note}</p></section>'
                continue
            items = ''
            for a, b, x in rows:
                row = f'<span>{esc(a)}</span><strong>{esc(b)}</strong>'
                items += f'<li><button type="button" data-m="{x:g}" data-cur="{cur}">{row}</button></li>' if x else f'<li><div>{row}</div></li>'
            hint = f'<p class="note hint">{esc(m["use"])}</p>' if any(x for *_, x in rows) else ''
            tables += f'<section class="card"><h2>{esc(name)}</h2>{hint}<ul class="ages">{items}</ul><p class="note">{note}</p></section>'
        links = [(CH[l]['slug'], CH[l]['h1']), (PL[l]['slug'], PL[l]['h1']), (G[l]['slug'], G[l]['h1']), (c['slug'], c['h1']), (p['slug'], p['h1']), (p['home'], p['about']), ('privacy.html', p['privacy'])]
        v = {k: esc(x) for k, x in m.items() if isinstance(x, str)}
        first = next(x for x in m['tables'][0][2] if x[0].endswith('12') or x[0].startswith('12'))
        v.update(base=BASE, alternates='', jsonld=json.dumps(ld, ensure_ascii=False), js=json.dumps(m['js'], ensure_ascii=False), tables=tables, cur0=m['tables'][0][1], m0=f'{first[2]:g}',
                 facts=''.join(f'<dt>{esc(a)}</dt><dd>{esc(b)}</dd>' for a, b in m['facts']), steps=''.join(f'<li>{esc(x)}</li>' for x in m['steps']),
                 factsNoteHtml=f'<p class="note">{m["factsNote"]}</p>', appTitle=esc(c['appTitle']), appText=esc(c['appText']), appCta=esc(p['appCta']),
                 footer=' · '.join(f'<a href="{a}">{esc(b)}</a>' for a, b in links) + f'<br><a href="{M[other]["slug"]}" hreflang="{M[other]["lang"]}" lang="{M[other]["lang"]}">{esc(m["other"])}</a>')
        render('guide.template.html', v, m['slug'], change)

def frame(body, css):
    """The guide page's head and styles around another body."""
    def change(t):
        return t[:t.index('<main>')].replace('</style>', css, 1) + body
    return change

def build_sheets():
    esc = html.escape
    body, css = (ROOT / 'tools' / 'sheet.part.html').read_text(), (ROOT / 'tools' / 'sheet.css').read_text()
    for l, s in S.items():
        p, c = P[l], C[l]
        other = next(x for x in S if x != l)
        width, height = s['size'].split()
        ld = {'@context':'https://schema.org','@type':'WebPage','name':s['h1'],'description':s['desc'],'inLanguage':l,'url':BASE+s['slug'],'dateModified':'2026-12-22'}
        links = s['links'] + [(R[l]['slug'], R[l]['h1']), (c['slug'], c['h1']), (p['slug'], p['h1']), (p['home'], p['about']), ('privacy.html', p['privacy'])]
        cells = '<tr>' + '<td></td>' * (len(s['cols']) - 1) + '<td><span class="box"></span></td></tr>'
        v = {k: esc(x) for k, x in s.items() if isinstance(x, str)}
        v.update(lang=l, base=BASE, width=width, height=height, alternates=alternates({x: y['slug'] for x, y in S.items()}).replace('hreflang="x-default" href="' + BASE + S['de']['slug'], 'hreflang="x-default" href="' + BASE + S['en']['slug']),
                 jsonld=json.dumps(ld, ensure_ascii=False), heads=''.join(f'<th scope="col">{esc(x)}</th>' for x in s['cols']), rowsHtml=cells * s['rows'],
                 howHtml=''.join(f'<li>{esc(x)}</li>' for x in s['how']), qr=(ROOT / 'tools' / f'qr-{l}.svg').read_text().replace('<svg', '<svg aria-hidden="true"', 1),
                 appTitle=esc(c['appTitle']), appText=esc(c['appText']), appCta=esc(p['appCta']),
                 footer=' · '.join(f'<a href="{a}">{esc(b)}</a>' for a, b in links) + f'<br><a href="{S[other]["slug"]}" hreflang="{other}" lang="{other}">{esc(s["other"])}</a>')
        render('guide.template.html', v, s['slug'], frame(body, css))

def build_jobs():
    esc, p, c = html.escape, P['de'], C['de']
    ld = {'@context':'https://schema.org','@type':'Article','headline':J['h1'],'description':J['desc'],'inLanguage':'de','url':BASE+J['slug'],'dateModified':'2026-12-22','image':BASE+'icon.png','author':{'@type':'Organization','name':'Pockey','url':BASE}}
    rules = ''.join(f'<section class="card"><h2>{esc(t)}</h2><dl>' + ''.join(f'<dt>{esc(a)}</dt><dd>{esc(b)}</dd>' for a, b in rows) + f'</dl><p class="note">{note}</p></section>' for t, rows, note in J['rules'])
    lists = ''.join(f'<section class="card"><h2>{esc(t)}</h2><ul class="places">' + ''.join(f'<li><a href="{u}">{esc(a)}</a><span>{esc(b)}</span><strong>{esc(w)}</strong></li>' for a, b, w, u in rows) + f'</ul><p class="note">{note}</p></section>' for t, rows, note in J['lists'])
    links = [(S['de']['slug'], S['de']['h1']), (G['de']['slug'], G['de']['h1']), (G2['de']['slug'], G2['de']['h1']), (M['de']['slug'], M['de']['h1']), (p['slug'], p['h1']), (p['home'], p['about']), ('privacy.html', p['privacy'])]
    v = dict(title=esc(J['title']), desc=esc(J['desc']), slug=J['slug'], lang='de', base=BASE, alternates='', jsonld=json.dumps(ld, ensure_ascii=False))
    body = f'''<main>
  <h1>{esc(J['h1'])}</h1>
  <p class="lead">{esc(J['lead'])}</p>
  <p class="updated">{esc(J['updated'])}</p>
  <div class="two">{rules}</div>
  <div class="two">{lists}</div>
  <p class="more">{J['more']}</p>
  <div class="card app">
    <div><h2>{esc(J['sheetTitle'])}</h2><p>{esc(J['sheetText'])}</p></div>
    <a class="cta light" href="{S['de']['slug']}">{esc(J['sheetCta'])}</a>
  </div>
  <section class="card"><h2>{esc(J['stepsTitle'])}</h2><ol>{''.join(f'<li>{esc(x)}</li>' for x in J['steps'])}</ol></section>
  <div class="card app">
    <img src="icon.png" alt="">
    <div><h2>{esc(c['appTitle'])}</h2><p>{esc(c['appText'])}</p></div>
    <a class="cta" href="https://apps.apple.com/app/id1586378254">{esc(p['appCta'])}</a>
  </div>
  <footer>{' · '.join(f'<a href="{a}">{esc(b)}</a>' for a, b in links)}</footer>
</main>
</body>
</html>
'''
    css = '''  .places { list-style:none; } .places li { display:grid; grid-template-columns:minmax(0,1fr) auto; gap:0 14px; align-items:center; padding:10px 0; border-top:1px solid var(--line); } .places li:first-child { border:0; }
  .places a { font-weight:600; min-height:32px; display:flex; align-items:center; } .places span { grid-column:1; font-size:15px; } .places strong { grid-column:2; grid-row:1/3; text-align:right; font-variant-numeric:tabular-nums; } .more { margin-top:16px; } .two { align-items:start; }
</style>'''
    render('guide.template.html', v, J['slug'], frame(body, css))

def printable(texts, form, sheet, script, extra='printables.css'):
    """One fill-in-and-print page per language: a form next to a sheet that prints as one page."""
    esc = html.escape
    css = (ROOT / 'tools' / 'sheet.css').read_text().replace('</style>\n', '') + (ROOT / 'tools' / extra).read_text()
    files = {l: texts[l]['slug'] for l in P if l in texts}
    for l, t in texts.items():
        p, c = P[l], C[l]
        width, height = t['size'].split()
        ld = {'@context':'https://schema.org','@type':'WebPage','name':t['h1'],'description':t['desc'],'inLanguage':l,'url':BASE+t['slug'],'dateModified':t.get('modified', '2026-12-23')}
        links = [t.get('link', (c['slug'], c['h1']))] + [(x[l]['slug'], x[l]['h1']) for x in (CH, PL, S, R) if x is not texts and l in x] + [(p['slug'], p['h1']), (p['home'], p['about']), ('privacy.html', p['privacy'])]
        body = f'''<main>
  <h1>{esc(t['h1'])}</h1>
  <p class="lead">{esc(t['lead'])}</p>
  <div class="make">
    <section class="card form"><h2>{esc(t['fieldsTitle'])}</h2>
      {form(l, t)}
      <button class="primary" id="print" type="button">{esc(t['printText'])}</button>
      <a class="plain" href="{t['pdf']}" download>{esc(t['blank'])}</a>
      <p class="note">{esc(t['private'])}</p>
    </section>
    <div class="paper">{sheet(l, t).replace('</article>', f'<footer><div><strong>{esc(t["footTitle"])}</strong><br>{esc(t["foot"])}</div>{(ROOT / "tools" / f"qr-{l}.svg").read_text().replace("<svg", '<svg aria-hidden="true"', 1)}</footer></article>')}</div>
  </div>{chores_by_age(t)}{popular_challenges(t)}
  <div class="two">
    <section class="card"><h2>{esc(t['howTitle'])}</h2><ol>{''.join(f'<li>{esc(x)}</li>' for x in t['how'])}</ol></section>
    <section class="card"><h2>{esc(t['tipTitle'])}</h2><p>{t['tip']}</p></section>
  </div>
  <div class="card app">
    <img src="icon.png" alt="">
    <div><h2>{esc(c['appTitle'])}</h2><p>{esc(c['appText'])}</p></div>
    <a class="cta" href="https://apps.apple.com/app/id1586378254">{esc(p['appCta'])}</a>
  </div>
  <footer>{' · '.join(f'<a href="{a}">{esc(b)}</a>' for a, b in links)}<br>{languages(files, l)}</footer>
</main>
<script>
{script(l, t)}
document.getElementById('print').addEventListener('click', () => print());
</script>
</body>
</html>
'''
        v = dict(title=esc(t['title']), desc=esc(t['desc']), slug=t['slug'], lang=l, base=BASE, jsonld=json.dumps(ld, ensure_ascii=False), ratio=t['ratio'], size=t['size'], width=width, height=height,
                 alternates=alternates(files))
        render('guide.template.html', v, t['slug'], frame(body, css.replace('</style>', AGES_CSS if t.get('ages') else PICKS_CSS) if t.get('ages') or t.get('popular') else css))

def build_challenge():
    esc = html.escape
    def form(l, t):
        options = ''.join(f'<option{" selected" if x == t["cur"] else ""}>{x}</option>' for x in ('€', 'CHF', '$', '£', 'R$'))
        return f'''<label>{esc(t['goal'])}<input id="goal" autocomplete="off" maxlength="40" value="{esc(t['goalV'])}"></label>
      <div class="pair"><label>{esc(t['amount'])}<input id="amount" type="number" inputmode="decimal" min="10" max="99999" step="any" value="260"></label><label>{esc(t['currency'])}<select id="cur">{options}</select></label></div>
      <label>{esc(t['weeks'])}<select id="weeks"><option>12</option><option>26</option><option selected>52</option></select></label>
      <label>{esc(t['mode'])}<select id="mode"><option value="equal">{esc(t['equal'])}</option><option value="rising">{esc(t['rising'])}</option></select></label>
      <p id="bad" role="alert"></p>'''
    def sheet(l, t):
        return f'''<article class="sheet challenge" aria-label="{esc(t['sheet'])}"><header><div><p class="st" id="sTitle"></p><p class="so" id="sPer"></p></div>
        <dl><div><dt>{esc(t['total'])}</dt><dd id="sTotal"></dd></div><div><dt>{esc(t['name'])}</dt><dd></dd></div><div><dt>{esc(t['start'])}</dt><dd></dd></div></dl></header>
      <ol class="boxes" id="boxes"></ol></article>'''
    def script(l, t):
        texts = json.dumps({k: t[k] for k in ('locale', 'sheet', 'per', 'same', 'sameExact', 'bad')}, ensure_ascii=False)
        return 'const T = ' + texts + (ROOT / 'tools' / 'challenge.js').read_text()
    printable(CH, form, sheet, script)

AGES_CSS = '''  .ages-card { margin-top:20px; } .ages-card h3 { font-size:17px; margin:18px 0 8px; } .chips { display:flex; flex-wrap:wrap; gap:8px; } .chips button { font-weight:500; } #full { font-weight:600; margin-top:14px; } #full:empty { display:none; } .ages-card .note:last-child { margin-top:18px; }
</style>'''

def chores_by_age(t):
    """Chores to tap into the chart. Only for texts that have them."""
    a = t.get('ages')
    if not a: return ''
    groups = ''.join(f'<h3>{html.escape(g)}</h3><div class="chips">' + ''.join(f'<button type="button" aria-pressed="false">{html.escape(x)}</button>' for x in items) + '</div>' for g, items in a['groups'])
    return f'''
  <section class="card ages-card" id="ages"><h2>{html.escape(a['title'])}</h2><p class="note">{html.escape(a['hint'])}</p>{groups}<p id="full" role="status" data-text="{html.escape(a['full'])}"></p><p class="note">{a['note']}</p></section>'''

PICKS_CSS = '''  #popular { margin-top:20px; } .paper { scroll-margin-top:16px; } .picks { display:grid; grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr)); gap:10px; margin-top:16px; } .picks button { text-align:left; padding:12px 14px; } .picks span { display:block; font-size:15px; font-weight:500; }
</style>'''
POPULAR = [(1378, 52, 'rising'), (100, 12, 'equal'), (300, 12, 'equal'), (500, 26, 'equal'), (1000, 52, 'equal'), (5000, 52, 'equal')]

def popular_challenges(t):
    """Well-known challenges that fill in the form. Amounts without a currency, because the form has its own."""
    a = t.get('popular')
    if not a: return ''
    def button(total, weeks, mode):
        # Evenly split challenges get whole amounts, as in challenge.js. The classic one is explained in words.
        low, rest = divmod(total, weeks)
        per = a['classic'] if mode == 'rising' else a['range'].format(a=low, b=low + 1) if rest else a['same'].format(a=low)
        return f'<button type="button" aria-pressed="false" data-pick="{total},{weeks},{mode}">{html.escape(a["name"].format(t=total, w=weeks))}<span>{html.escape(per)}</span></button>'
    return f'''
  <section class="card" id="popular"><h2>{html.escape(a['title'])}</h2><p class="note">{html.escape(a['hint'])}</p><div class="picks">{''.join(button(*x) for x in POPULAR)}</div></section>'''

def build_plan():
    esc = html.escape
    def form(l, t):
        rows = ''.join(f'<div><input data-to="c{i}" aria-label="{esc(t["chore"])} {i + 1}" autocomplete="off" maxlength="34" value="{esc(a)}"><input data-to="w{i}" aria-label="{esc(t["who"])} {i + 1}" autocomplete="off" maxlength="16" value="{esc(b)}"></div>' for i, (a, b) in enumerate(t['rows']))
        return f'<div class="rowsf"><div class="hd"><span>{esc(t["chore"])}</span><span>{esc(t["who"])}</span></div>{rows}</div>'
    def sheet(l, t):
        heads = ''.join(f'<th scope="col">{esc(x)}</th>' for x in [t['chore'], t['who'], *t['days']])
        ticks = '<td><span class="box"></span></td>' * 7
        rows = ''.join(f'<tr><td data-show="c{i}"></td><td data-show="w{i}"></td>{ticks}</tr>' for i in range(len(t['rows'])))
        return f'''<article class="sheet plan" aria-label="{esc(t['sheet'])}"><header><p class="st">{esc(t['sheet'])}</p><dl><div><dt>{esc(t['week'])}</dt><dd></dd></div></dl></header>
      <table><thead><tr>{heads}</tr></thead><tbody>{rows}<tr class="ex"><td>{esc(t['extra'])}</td><td></td>{'<td></td>' * 7}</tr></tbody></table></article>'''
    def script(l, t):
        return '''document.querySelectorAll('[data-to]').forEach(i => {
  const show = () => document.querySelector('[data-show=' + i.dataset.to + ']').textContent = i.value.trim();
  i.addEventListener('input', show); show();
});''' + ('''
const chores = [...document.querySelectorAll('[data-to^=c]')], chips = [...document.querySelectorAll('.chips button')], full = document.getElementById('full');
const row = text => chores.find(i => i.value.trim() === text);
const mark = () => chips.forEach(b => b.setAttribute('aria-pressed', !!row(b.textContent)));
chips.forEach(b => b.addEventListener('click', () => {
  const on = row(b.textContent), i = on || row('');
  full.textContent = i ? '' : full.dataset.text;
  if (i) { i.value = on ? '' : b.textContent; i.dispatchEvent(new Event('input')); }
}));
chores.forEach(i => i.addEventListener('input', () => { full.textContent = ''; mark(); })); mark();''' if t.get('ages') else '')
    printable(PL, form, sheet, script)

def build_receipt():
    esc = html.escape
    def form(l, t):
        text = lambda k, more='': f'<label>{esc(t[k])}<input data-to="{k}" autocomplete="off" maxlength="60"{more}></label>'
        options = ''.join(f'<option{" selected" if x == t["cur"] else ""}>{x}</option>' for x in ('€', 'CHF', '$', '£', 'R$'))
        field = lambda k, more: f'<label>{esc(t[k])}<input data-k="{k}" autocomplete="off" {more}></label>'
        job = (field('date', 'type="date"') + field('what', f'maxlength="30" value="{esc(t["whatV"])}"') + field('hours', 'type="number" inputmode="decimal" min="0" max="999" step="any" value="3"')
               + field('rate', f'type="number" inputmode="decimal" min="0" max="9999" step="any" value="{t["rate0"]}"') + f'<button class="quiet remove" type="button">{esc(t["remove"])}</button>')
        return f'''<div class="job"><label>{esc(t['kind'])}<select id="kind"><option value="receipt">{esc(t['receipt'])}</option><option value="invoice">{esc(t['invoice'])}</option></select></label><label>{esc(t['currency'])}<select id="cur">{options}</select></label></div>
      {text('fromName')}{text('fromAddress')}{text('toName')}{text('kids')}
      <fieldset><legend>{esc(t['jobs'])}</legend><div id="jobs"><div class="job">{job}</div></div><button class="quiet" id="add" type="button">{esc(t['add'])}</button></fieldset>
      <label><span id="payLabel"></span><input id="pay" data-to="pay" autocomplete="off" maxlength="60" value="{esc(t['payReceipt'])}"></label>
      <div class="job"><label>{esc(t['issued'])}<input type="date" data-to="issued"></label><label>{esc(t['number'])}<input data-to="number" autocomplete="off" maxlength="12"></label></div>'''
    def sheet(l, t):
        line = lambda k, label=None: f'<div><dt>{esc(label or t[k])}</dt><dd id="s-{k}"></dd></div>'
        heads = ''.join(f'<th scope="col">{esc(t[k])}</th>' for k in ('date', 'what', 'hours', 'rate', 'amount'))
        return f'''<article class="sheet receipt" aria-label="{esc(t['receipt'])}"><header><p class="st" id="sKind"></p><dl>{line('number')}{line('issued')}</dl></header>
      <div class="who"><dl>{line('fromName')}{line('fromAddress', t['address'])}</dl><dl>{line('toName')}{line('kids')}</dl></div>
      <table><thead><tr>{heads}</tr></thead><tbody id="sRows">{('<tr>' + '<td></td>' * 5 + '</tr>') * 10}</tbody></table>
      <div class="totalrow"><span>{esc(t['total'])}</span><output id="sTotal"></output></div>
      <div class="end"><dl><div><dt id="sPay"></dt><dd id="s-pay"></dd></div></dl><div class="signs">{esc(t['sign'])}</div></div></article>'''
    def script(l, t):
        texts = json.dumps({k: t[k] for k in ('locale', 'receipt', 'invoice', 'paidBy', 'payTo', 'payReceipt', 'payInvoice')}, ensure_ascii=False)
        return 'const T = ' + texts + (ROOT / 'tools' / 'receipt.js').read_text()
    printable(R, form, sheet, script, 'receipt.css')

def build_track():
    esc = html.escape
    css = """  .ways { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:16px; margin-bottom:16px; } .ways .card { display:flex; flex-direction:column; } .ways p { margin-bottom:18px; } .ways .cta { margin-top:auto; text-align:center; }
  .cmp tr:first-child td { border:0; } .cmp th,.cmp td { text-align:left; vertical-align:top; padding:11px 10px 11px 0; } .cmp th { font-weight:600; } .cmp td:last-child { font-weight:600; }
  .notes { padding-left:22px; } .notes li { margin-bottom:10px; } .shot { display:grid; grid-template-columns:minmax(0,1fr) 230px; gap:28px; margin-top:16px; padding-bottom:0; overflow:hidden; } .shot h2:not(:first-child) { margin-top:26px; }
  .shot div:last-child { height:380px; } .shot img { display:block; width:230px; height:auto; border-radius:32px 32px 0 0; border:7px solid #1c0f14; border-bottom:0; } .shot > div:first-child { padding-bottom:24px; }
  @media (max-width:760px) { .ways { grid-template-columns:minmax(0,1fr); } .cmp table,.cmp tbody,.cmp tr,.cmp th,.cmp td { display:block; } .cmp tr:first-child { display:none; } .cmp tr { padding:14px 0; border-top:1px solid var(--line); } .cmp tr:nth-child(2) { border:0; } .cmp th,.cmp td { border:0; padding:2px 0; font-size:16px; } .cmp td { display:grid; grid-template-columns:6.5em minmax(0,1fr); gap:10px; } .cmp td::before { content:attr(data-l); font-weight:400; } .shot { grid-template-columns:minmax(0,1fr); } .shot div:last-child { justify-self:center; height:320px; } }
</style>"""
    for l, t in T.items():
        p, c = P[l], C[l]
        other = next(x for x in T if x != l)
        ld = {'@context':'https://schema.org','@type':'Article','headline':t['h1'],'description':t['desc'],'inLanguage':l,'url':BASE+t['slug'],'dateModified':'2026-12-30','image':f'{BASE}img/{l}-og.jpg','author':{'@type':'Organization','name':'Pockey','url':BASE}}
        to = dict(sheet=S[l]['slug'], timer=p['slug'], app='https://apps.apple.com/app/id1586378254')
        ways = ''.join(f'<section class="card"><h2>{esc(a)}</h2><p>{esc(b)}</p><a class="cta{"" if k == "app" else " light"}" href="{to[k]}">{esc(cta)}</a></section>' for a, b, cta, k in t['ways'])
        head = '<tr>' + '<td></td>' + ''.join(f'<th scope="col">{esc(x)}</th>' for x in t['heads'][1:]) + '</tr>'
        rows = ''.join(f'<tr><th scope="row">{esc(a)}</th>' + ''.join(f'<td data-l="{esc(h)}">{esc(x)}</td>' for h, x in zip(t['heads'][1:], cells)) + '</tr>' for a, *cells in t['rows'])
        links = [(c['slug'], c['h1']), (G[l]['slug'], G[l]['h1']), (G2[l]['slug'], G2[l]['h1']), (R[l]['slug'], R[l]['h1']), (p['home'], p['about']), ('privacy.html', p['privacy'])]
        body = f'''<main>
  <h1>{esc(t['h1'])}</h1>
  <p class="lead">{esc(t['lead'])}</p>
  <div class="ways">{ways}</div>
  <section class="card cmp"><h2>{esc(t['tableTitle'])}</h2><table>{head}{rows}</table></section>
  <section class="card shot"><div><h2>{esc(t['noteHeads'])}</h2><ul class="notes">{''.join(f'<li>{esc(x)}</li>' for x in t['notes'])}</ul>
    <h2>{esc(t['exTitle'])}</h2><p>{esc(t['ex'])}</p><p><a href="{c['slug']}">{esc(t['exLink'])}</a></p></div>
    <div><img src="img/{l}-main.jpg" width="600" height="1304" loading="lazy" alt="{esc(t['phoneAlt'])}"></div></section>
  <footer>{' · '.join(f'<a href="{a}">{esc(b)}</a>' for a, b in links)}<br><a href="{T[other]['slug']}" hreflang="{other}" lang="{other}">{esc(t['other'])}</a></footer>
</main>
</body>
</html>
'''
        v = dict(title=esc(t['title']), desc=esc(t['desc']), slug=t['slug'], lang=l, base=BASE, jsonld=json.dumps(ld, ensure_ascii=False), alternates=alternates({x: y['slug'] for x, y in T.items()}))
        render('guide.template.html', v, t['slug'], frame(body, css))

def build_homes():
    files = {l: p['home'] for l, p in P.items()}
    block = lambda rows: '\n'.join(f'<div><h3>{html.escape(a)}</h3><p>{html.escape(b)}</p></div>' for a, b in rows)
    for l, h in H.items():
        p = P[l]
        ld = {'@context':'https://schema.org','@type':'MobileApplication','name':'Pockey','operatingSystem':'iOS','applicationCategory':'UtilitiesApplication','description':h['desc'],'image':BASE+'icon.png','url':'https://apps.apple.com/app/id1586378254','offers':{'@type':'Offer','price':'0','priceCurrency':p['cur']}}
        links = [(p['slug'], p['h1'])] + [(C[l]['slug'], C[l]['h1'])] + guide_link(l) + [('privacy.html', p['privacy'])]
        v = {k: html.escape(x) for k, x in h.items() if isinstance(x, str)}
        v.update(lang=l, base=BASE, canonical=BASE + ('' if p['home'] == 'index.html' else p['home']), alternates=alternates(files), jsonld=json.dumps(ld, ensure_ascii=False), timer=p['slug'],
                 features=block(h['features']), pro=block(h['pro']), faq=block(h['faq']),
                 footer=' · '.join(f'<a href="{a}">{html.escape(b)}</a>' for a, b in links) + '<br>' + languages(files, l) + '<br>© Erik Schnell')
        render('home.template.html', v, p['home'])

def build_sitemap():
    pages = [p['home'] for p in P.values()] + [p['slug'] for p in P.values()] + [c['slug'] for c in C.values()] + [x['slug'] for d in (G, G2, M, S, R, CH, PL, T) for x in d.values()] + [J['slug']]
    path = ROOT / 'sitemap.xml'
    before = dict(re.findall(r'<loc>(.*?)</loc><lastmod>(.*?)</lastmod>', path.read_text()))
    def modified(f, url):
        """Keep the date unless the page differs from the last commit in more than its preview picture and footer links."""
        text = lambda t: re.sub(r'<meta [^>]*(?:og:image|twitter:)[^>]*>\n?|<footer>.*?</footer>', '', t, flags=re.S)
        old = subprocess.run(['git', 'show', 'HEAD:' + f], cwd=ROOT, capture_output=True, text=True).stdout
        same = text(old) == text((ROOT / f).read_text())
        if same and url in before: return before[url]
        if same: return subprocess.run(['git', 'log', '-1', '--format=%as', '--', f], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return datetime.date.today().isoformat()
    urls = [(f, BASE + ('' if f == 'index.html' else f)) for f in pages]
    rows = ''.join(f'  <url><loc>{u}</loc><lastmod>{modified(f, u)}</lastmod></url>\n' for f, u in urls)
    path.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + '</urlset>\n')

if __name__ == '__main__':
    build_timers(); build_calcs(); build_guides(G, G2); build_guides(G2, G); build_pocketmoney(); build_sheets(); build_jobs(); build_challenge(); build_plan(); build_receipt(); build_track(); build_homes(); build_sitemap()
    print('ok')
