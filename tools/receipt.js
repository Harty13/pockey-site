, $ = id => document.getElementById(id), list = $('jobs'), first = list.firstElementChild.cloneNode(true);
const number = (x, min, max) => x.toLocaleString($('cur').value === 'CHF' ? 'de-CH' : T.locale, { minimumFractionDigits: min, maximumFractionDigits: max });
const money = x => { const c = $('cur').value, n = number(x, 2, 2); return c === '€' ? (T.locale === 'nl-NL' ? '€\u00a0' + n : n + '\u00a0€') : c === 'CHF' || c === 'R$' ? c + '\u00a0' + n : c + n; };
// Browsers without a date picker let people type the date, then it stays as typed.
const day = v => /^\d{4}-\d\d-\d\d$/.test(v) ? new Date(v + 'T12:00').toLocaleDateString(T.locale, T.locale === 'pt-BR' ? undefined : { day: 'numeric', month: 'short', year: 'numeric' }) : v.trim();
function show() {
  const receipt = $('kind').value === 'receipt';
  $('sKind').textContent = receipt ? T.receipt : T.invoice;
  $('sPay').textContent = $('payLabel').textContent = receipt ? T.paidBy : T.payTo;
  for (const i of document.querySelectorAll('[data-to]')) $('s-' + i.dataset.to).textContent = i.type === 'date' ? day(i.value) : i.value.trim();
  let cents = 0;
  const rows = [...$('sRows').rows];
  rows.forEach((row, i) => {
    const job = list.children[i], get = k => job ? job.querySelector('[data-k=' + k + ']').value : '';
    const h = parseFloat(get('hours')), r = parseFloat(get('rate')), sum = h > 0 && r > 0 ? Math.round(h * r * 100) : 0, c = row.cells;
    cents += sum;
    c[0].textContent = day(get('date')); c[1].textContent = get('what').trim();
    c[2].textContent = h > 0 ? number(h, 0, 2) : ''; c[3].textContent = r > 0 ? money(r) : ''; c[4].textContent = sum ? money(sum / 100) : '';
  });
  $('sTotal').textContent = cents ? money(cents / 100) : '';
  $('add').hidden = list.children.length >= rows.length;
  list.querySelectorAll('.remove').forEach(b => b.hidden = list.children.length === 1);
}
const now = new Date(), today = new Date(now - now.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
document.querySelector('[data-to=issued]').value = list.querySelector('[data-k=date]').value = today;
$('add').addEventListener('click', () => {
  const job = first.cloneNode(true), last = list.lastElementChild;
  for (const k of ['what', 'rate']) job.querySelector('[data-k=' + k + ']').value = last.querySelector('[data-k=' + k + ']').value;
  job.querySelector('[data-k=hours]').value = '';
  list.append(job); show(); job.querySelector('[data-k=date]').focus();
});
list.addEventListener('click', e => { if (e.target.closest('.remove')) { e.target.closest('.job').remove(); show(); } });
$('kind').addEventListener('change', () => { $('pay').value = $('kind').value === 'receipt' ? T.payReceipt : T.payInvoice; });
document.querySelector('.form').addEventListener('input', show); document.querySelector('.form').addEventListener('change', show); show();
