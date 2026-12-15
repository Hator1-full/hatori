// Obrazek OG 1200×630, ikona apple-touch 180×180 i favicon dla sites/szkico.
//   node studio/tools/make_og.js
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../..');
const S = R + '/sites/szkico/img/';
const logo = fs.readFileSync(R + '/studio/brand/logo/szkico-lockup-light.svg', 'utf8');
const avatar = fs.readFileSync(R + '/studio/brand/logo/szkico-avatar.svg', 'utf8');
const font = 'file://' + R + '/sites/szkico/fonts/jost-latin-ext-wght-normal.woff2';
const font2 = 'file://' + R + '/sites/szkico/fonts/jost-latin-wght-normal.woff2';
const css = `@font-face{font-family:Jost;src:url(${font2}) format('woff2');font-weight:100 900;unicode-range:U+0000-00FF}@font-face{font-family:Jost;src:url(${font}) format('woff2');font-weight:100 900}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;overflow:hidden;font-family:Jost;background:#111213}
.bg{position:absolute;inset:0;background:url(file://${S}p983.webp) center/cover;filter:grayscale(1) brightness(.62)}
.sh{position:absolute;inset:0;background:linear-gradient(90deg,rgba(17,18,19,.82),rgba(17,18,19,.25) 70%),linear-gradient(0deg,rgba(17,18,19,.75),transparent 60%)}
.logo{position:absolute;left:84px;top:78px;width:236px}.logo svg{width:100%;height:auto;display:block}
h1{position:absolute;left:84px;bottom:86px;font-weight:500;font-size:88px;line-height:1.04;color:#F7F7F5;letter-spacing:-.01em}
h1 span{color:#A9ABA8}`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1200, height: 630}});
  const tmp = R + '/studio/tools/.og-tmp.html';
  fs.writeFileSync(tmp, `<!doctype html><meta charset="utf-8"><style>${css}</style><div class="bg"></div><div class="sh"></div><div class="logo">${logo}</div><h1>Od szkicu<br><span>do strony.</span></h1>`);
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  fs.unlinkSync(tmp);
  await p.screenshot({path: S + 'og.jpg', type: 'jpeg', quality: 86});
  const q = await b.newPage({viewport: {width: 180, height: 180}});
  await q.setContent(`<style>*{margin:0}svg{width:180px;height:180px;display:block}</style>${avatar}`);
  await q.screenshot({path: S + 'apple-touch-icon.png'});
  await b.close();
  fs.copyFileSync(R + '/studio/brand/logo/szkico-favicon.svg', S + 'favicon.svg');
  console.log('ok og.jpg, apple-touch-icon.png, favicon.svg');
})();
