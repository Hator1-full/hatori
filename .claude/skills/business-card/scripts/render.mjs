#!/usr/bin/env node
// Рендер макета визитки (HTML) в печатный PDF с вылетами и PNG-превью 300 dpi.
// Каждая сторона — элемент <section class="card"> в HTML.
//
//   node render.mjs card.html [--size ru|eu|us|square|euro-flyer|a6|badge|WxH] [--bleed 2] [--marks] [--out name]

import { createRequire } from 'node:module';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import fs from 'node:fs';

const require = createRequire(import.meta.url);
let chromium;
try {
  ({ chromium } = require('playwright'));
} catch {
  ({ chromium } = await import('playwright'));
}

const SIZES = {
  ru: [90, 50],
  eu: [85, 55],
  us: [88.9, 50.8],
  square: [65, 65],
  'euro-flyer': [99, 210],
  a6: [105, 148],
  badge: [86, 54],
};

const args = process.argv.slice(2);
const opt = (name, def) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 ? args[i + 1] : def;
};
const input = args.find((a, i) => !a.startsWith('--') && !(i > 0 && ['--size', '--bleed', '--out'].includes(args[i - 1])));
if (!input) {
  console.error('Использование: node render.mjs card.html [--size ru] [--bleed 2] [--marks] [--out name]');
  process.exit(1);
}

const sizeArg = opt('size', 'ru');
let [trimW, trimH] = SIZES[sizeArg] ?? sizeArg.split(/[x×]/).map(Number);
if (!trimW || !trimH) {
  console.error(`Неизвестный размер: ${sizeArg}. Используйте ${Object.keys(SIZES).join(', ')} или WxH в мм.`);
  process.exit(1);
}
const bleed = Number(opt('bleed', '2'));
const marks = args.includes('--marks');
const markZone = marks ? 6 : 0; // мм вокруг вылета под метки реза
const out = path.resolve(opt('out', input.replace(/\.html?$/i, '')));

const cardW = trimW + 2 * bleed;
const cardH = trimH + 2 * bleed;
const pageW = cardW + 2 * markZone;
const pageH = cardH + 2 * markZone;
const MM = 96 / 25.4; // CSS px в мм

const browser = await chromium.launch();
const page = await browser.newPage({
  viewport: { width: Math.ceil(pageW * MM), height: Math.ceil(pageH * MM) },
  deviceScaleFactor: 300 / 96,
});
await page.goto(pathToFileURL(path.resolve(input)).href, { waitUntil: 'networkidle' });

const count = await page.evaluate(({ trimW, trimH, bleed, markZone, marks }) => {
  const root = document.documentElement.style;
  root.setProperty('--trim-w', `${trimW}mm`);
  root.setProperty('--trim-h', `${trimH}mm`);
  root.setProperty('--bleed', `${bleed}mm`);

  const style = document.createElement('style');
  style.textContent = `
    @page { size: ${trimW + 2 * bleed + 2 * markZone}mm ${trimH + 2 * bleed + 2 * markZone}mm; margin: 0; }
    html, body { margin: 0 !important; padding: 0 !important; background: #fff !important; display: block !important; }
    .print-sheet { position: relative; width: ${trimW + 2 * bleed + 2 * markZone}mm; height: ${trimH + 2 * bleed + 2 * markZone}mm;
                   overflow: hidden; break-after: page; page-break-after: always; }
    .print-sheet:last-child { break-after: auto; page-break-after: auto; }
    .print-sheet > .card { position: absolute; left: ${markZone}mm; top: ${markZone}mm; margin: 0 !important;
                           width: ${trimW + 2 * bleed}mm !important; height: ${trimH + 2 * bleed}mm !important;
                           overflow: hidden; box-shadow: none !important; }
    .print-mark { position: absolute; background: #000; }
  `;
  document.head.appendChild(style);

  const cards = [...document.querySelectorAll('.card')];
  for (const card of cards) {
    const sheet = document.createElement('div');
    sheet.className = 'print-sheet';
    card.replaceWith(sheet);
    sheet.appendChild(card);
    if (!marks) continue;
    const L = markZone, T = markZone;
    const x1 = L + bleed, x2 = L + bleed + trimW, y1 = T + bleed, y2 = T + bleed + trimH;
    const len = markZone - 1, w = 0.1;
    const add = (css) => {
      const m = document.createElement('div');
      m.className = 'print-mark';
      Object.assign(m.style, css);
      sheet.appendChild(m);
    };
    for (const x of [x1, x2]) {
      add({ left: `${x - w / 2}mm`, top: '0', width: `${w}mm`, height: `${len}mm` });
      add({ left: `${x - w / 2}mm`, bottom: '0', width: `${w}mm`, height: `${len}mm` });
    }
    for (const y of [y1, y2]) {
      add({ top: `${y - w / 2}mm`, left: '0', height: `${w}mm`, width: `${len}mm` });
      add({ top: `${y - w / 2}mm`, right: '0', height: `${w}mm`, width: `${len}mm` });
    }
  }
  return cards.length;
}, { trimW, trimH, bleed, markZone, marks });

if (!count) {
  console.error('В HTML не найдено ни одного элемента .card — каждая сторона должна быть <section class="card">.');
  await browser.close();
  process.exit(1);
}

await page.evaluate(() => document.fonts.ready);

// Проверка: текст за пределами безопасной зоны (4 мм от реза)
const warnings = await page.evaluate(({ bleed, safe }) => {
  const MM = 96 / 25.4;
  const res = [];
  document.querySelectorAll('.card').forEach((card, i) => {
    const c = card.getBoundingClientRect();
    const box = { l: c.left + (bleed + safe) * MM, t: c.top + (bleed + safe) * MM,
                  r: c.right - (bleed + safe) * MM, b: c.bottom - (bleed + safe) * MM };
    const walker = document.createTreeWalker(card, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const n = walker.currentNode;
      if (!n.textContent.trim()) continue;
      const range = document.createRange();
      range.selectNodeContents(n);
      // По вертикали меряем кегль, а не область шрифта (у многих шрифтов она заметно выше букв)
      const half = parseFloat(getComputedStyle(n.parentElement).fontSize) / 2;
      for (const r of range.getClientRects()) {
        const mid = (r.top + r.bottom) / 2;
        if (r.left < box.l - 0.5 || mid - half < box.t - 0.5 || r.right > box.r + 0.5 || mid + half > box.b + 0.5) {
          res.push(`сторона ${i + 1}: «${n.textContent.trim().slice(0, 40)}» выходит за безопасную зону`);
          break;
        }
      }
      const fs = parseFloat(getComputedStyle(n.parentElement).fontSize) * 0.75; // px → pt
      if (fs < 6) res.push(`сторона ${i + 1}: «${n.textContent.trim().slice(0, 40)}» — ${fs.toFixed(1)} pt, мельче 6 pt`);
    }
  });
  return [...new Set(res)];
}, { bleed, safe: 4 });

await page.pdf({ path: `${out}.pdf`, preferCSSPageSize: true, printBackground: true });

const sheets = await page.$$('.print-sheet > .card');
for (let i = 0; i < sheets.length; i++) {
  const b = await sheets[i].boundingBox();
  await page.screenshot({
    path: `${out}-${i + 1}.png`,
    fullPage: true,
    clip: { x: b.x + bleed * MM, y: b.y + bleed * MM, width: trimW * MM, height: trimH * MM },
  });
}
await browser.close();

console.log(`PDF: ${out}.pdf — ${sheets.length} стр., ${pageW.toFixed(1)} × ${pageH.toFixed(1)} мм ` +
  `(обрез ${trimW} × ${trimH} мм, вылет ${bleed} мм${marks ? ', с метками реза' : ''})`);
console.log(`PNG-превью (300 dpi, по линии реза): ${sheets.map((_, i) => path.basename(`${out}-${i + 1}.png`)).join(', ')}`);
if (warnings.length) {
  console.log('\nПредупреждения:');
  warnings.forEach((w) => console.log(`  ⚠ ${w}`));
}
fs.existsSync(`${out}.pdf`) || process.exit(1);

// Проверка встроенных шрифтов (если установлен poppler-utils)
try {
  const { execFileSync } = await import('node:child_process');
  const fonts = execFileSync('pdffonts', [`${out}.pdf`], { encoding: 'utf8' });
  const type3 = [...new Set(fonts.split('\n').filter((l) => /Type 3/.test(l)).map((l) => l.split(/\s+/)[0].replace(/^[A-Z]{6}\+/, '')))];
  if (type3.length) {
    console.log(`\n⚠ Шрифты встроены как Type 3 (вариативные): ${type3.join(', ')}.` +
      '\n  Многие типографии такие PDF не принимают — замените на статичные из design/fonts/print/.');
  }
} catch { /* pdffonts не установлен — пропускаем */ }
