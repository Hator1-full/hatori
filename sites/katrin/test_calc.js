// node sites/katrin/test_calc.js — sprawdza kalkulator pakietów lasera na danych z data/salon.js
const assert = require('assert'), fs = require('fs');
const src = fs.readFileSync(__dirname + '/data/salon.js', 'utf8');
const S = JSON.parse(src.slice(src.indexOf('{'), src.lastIndexOf('}') + 1));
const { bestPrice } = require('./js/site.js');
const w = ids => bestPrice(new Set(ids), S.laser_women, S.packages_women);
assert.deepStrictEqual([w(['pachy', 'bikini_gl']).sum, w(['pachy', 'bikini_gl']).cost], [330, 300]);
assert.strictEqual(w(['pachy', 'bikini_gl', 'nogi', 'rece_pol']).cost, 790); // pakiet 820 droższy niż 620 + 170: błąd w cenniku salonu
assert.strictEqual(w(['pachy', 'bikini_gl', 'nogi', 'wasik']).cost, 620 + 70);
assert.strictEqual(w(['wasik']).cost, 70);
const m = bestPrice(new Set(['pachy', 'klatka', 'szyja']), S.laser_men, S.packages_men);
assert.strictEqual(m.cost, Math.min(390 + 220, 350 + 270)); // jeden pakiet z pachami, reszta osobno
console.log('kalkulator: ok');
