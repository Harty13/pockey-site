// Makes img/<language>-og.jpg, the preview picture for shared links, from the app picture and the home page headline.
// Run after the headlines change: node tools/og.js (needs Playwright)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), data = (f, type) => `data:image/${type};base64,` + fs.readFileSync(path.join(root, f)).toString('base64');
const homes = { en: 'index', de: 'de', fr: 'fr', it: 'it', es: 'es', nl: 'nl', 'pt-BR': 'pt' };
(async () => {
  const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [l, home] of Object.entries(homes)) {
    const h1 = fs.readFileSync(path.join(root, home + '.html'), 'utf8').match(/<h1>(.*?)<\/h1>/)[1];
    await page.setContent(`<html lang="${l}"><body style="margin:0;width:1200px;height:630px;overflow:hidden;position:relative;background:linear-gradient(120deg,#8e2f5a,#c4527a 50%,#f58a5b);color:#fff;font-family:Inter,system-ui,sans-serif">
      <div style="position:absolute;left:72px;top:0;width:620px;height:630px;display:flex;flex-direction:column;justify-content:center">
      <div style="display:flex;align-items:center;gap:18px;font-size:34px;font-weight:700"><img src="${data('icon.png', 'png')}" style="width:72px;height:72px;border-radius:17px">Pockey</div>
      <div style="font-size:62px;line-height:1.08;letter-spacing:-1.5px;font-weight:800;margin-top:34px;text-wrap:balance">${h1}</div></div>
      <img src="${data(`img/${l}-main.jpg`, 'jpeg')}" style="position:absolute;left:770px;top:56px;width:330px;border-radius:48px;border:9px solid #1c0f14;box-shadow:0 24px 60px rgba(20,0,20,.45)">`);
    await page.waitForTimeout(150);
    await page.screenshot({ path: path.join(root, 'img', l + '-og.jpg'), type: 'jpeg', quality: 86 });
  }
  await browser.close();
})();
