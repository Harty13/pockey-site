, $ = id => document.getElementById(id);
function parts(total, n, rising) {
  // Whole amounts where they fit, otherwise steps of 50 or 10 cents. Rounding the running sum keeps the total exact.
  const weight = i => rising ? i * (i + 1) / 2 : i, all = weight(n), cents = Math.round(total * 100);
  const step = [100, 50, 10, 5, 1].find(s => cents % s === 0 && cents / all >= s) || 1;
  const sum = i => Math.round(cents * weight(i) / all / step) * step;
  return Array.from({ length: n }, (_, i) => (sum(i + 1) - sum(i)) / 100);
}
function show() {
  const total = parseFloat($('amount').value), n = +$('weeks').value, rising = $('mode').value === 'rising', cur = $('cur').value;
  const ok = total >= 10 && total <= 99999;
  $('bad').textContent = ok ? '' : T.bad; $('print').disabled = !ok;
  if (!ok) return;
  const p = parts(total, n, rising), whole = p.every(x => x % 1 === 0);
  const number = (x, d) => x.toLocaleString(cur === 'CHF' ? 'de-CH' : T.locale, { minimumFractionDigits: d, maximumFractionDigits: d });
  const money = (x, d) => cur === '€' ? (T.locale === 'nl-NL' ? '€\u00a0' + number(x, d) : number(x, d) + ' €') : cur === 'CHF' ? 'CHF ' + number(x, d) : cur === 'R$' ? 'R$\u00a0' + number(x, d) : cur + number(x, d);
  const digits = x => whole && x % 1 === 0 ? 0 : 2, avg = total / n;
  const goal = $('goal').value.trim();
  $('sTitle').textContent = goal || T.sheet;
  $('sTotal').textContent = money(total, total % 1 ? 2 : 0);
  $('sPer').textContent = rising ? T.per.replace('{a}', money(p[0], digits(p[0]))).replace('{b}', money(p[n - 1], digits(p[n - 1])))
    : (Math.max(...p) === Math.min(...p) ? T.sameExact : T.same).replace('{a}', money(avg, Number.isInteger(avg) ? 0 : 2));
  const box = $('boxes');
  box.style.setProperty('--c', { 12: 3, 26: 4, 52: 4 }[n]);
  const longest = Math.max(...p.map(x => money(x, digits(x)).length));
  box.style.setProperty('--f', Math.min({ 12: 2.6, 26: 2.2, 52: 1.9 }[n], { 12: 24, 26: 18, 52: 13.5 }[n] / longest) + 'em');
  box.replaceChildren(...p.map((x, i) => {
    const li = document.createElement('li'), small = document.createElement('small');
    small.textContent = i + 1; li.append(small, money(x, digits(x))); return li;
  }));
}
const picks = [...document.querySelectorAll('[data-pick]')], fields = ['amount', 'weeks', 'mode'];
const mark = () => picks.forEach(b => b.setAttribute('aria-pressed', b.dataset.pick === fields.map(f => $(f).value).join()));
picks.forEach(b => b.addEventListener('click', () => {
  b.dataset.pick.split(',').forEach((v, i) => { $(fields[i]).value = v; });
  show(); mark();
  document.querySelector('.paper').scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
}));
document.querySelector('.form').addEventListener('input', () => { show(); mark(); }); show(); mark();
