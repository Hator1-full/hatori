// szkico.pl: живые посетители (Cloudflare Web Analytics, без ботов) с https://szkico.pl/api/stats (воркер studio/tools/stats_worker).
const URL_STATS = "https://szkico.pl/api/stats";
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o });
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    hero: (label, value, font = 34, o = {}) => VStack({ align: "leading", spacing: 2 }, t(label, 15, "regular", { color: gray }), t(value, font, "bold", { contentTransition: "numericText", accentable: true, ...o })),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };
const P = (light, dark) => ({ light, dark }), CORAL = "#E8675F", LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const { t, second, hero, root, muted } = system({ ground: P("#1A1B1C", "#111213"), well: P("#26282A", "#1C1D1F"), ink: "#F7F7F5", gray: "#F7F7F5B8", muted: "#F7F7F59E", accent: CORAL });
const TICK = "#F7F7F540";

const plural = (n, one, few, many) => { const m10 = n % 10, m100 = n % 100; return n + " " + (m10 === 1 && m100 !== 11 ? one : m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14) ? few : many); };
const short = n => (n >= 10000 ? Math.round(n / 1000) + "K" : n >= 1000 ? (n / 1000).toFixed(1) + "K" : String(n));
const pageName = p => (!p || p === "/" ? "Главная" : p.replace(/\/$/, ""));
const hostName = h => (!h ? "Прямой заход" : h.replace(/^www\./, "").replace(/^l\.|^lm\./, ""));
const sayDate = (d, locale) => new Intl.DateTimeFormat(locale, { day: "numeric", month: "short", timeZone: "UTC" }).format(new Date(d + "T12:00:00Z"));

// Мотив: линейка из 14 рисок, высота = люди за день, сегодняшняя риска коралловая.
const ruler = (days, w, h, bw) => { const hi = Math.max(1, ...days.map(x => x.v));
  return HStack({ spacing: (w - days.length * bw) / (days.length - 1), align: "bottom", height: h, width: w, label: "Люди за 14 дней" }, days.map((x, i) => { const last = i === days.length - 1;
    return Capsule({ fill: last ? CORAL : x.v > 0 ? "#F7F7F5A6" : TICK, width: bw, height: Math.max(bw, h * x.v / hi), accentable: last }); })); };
const rulerBlock = (s, w, h, bw, locale) => VStack({ align: "leading", spacing: 4, width: w }, ruler(s.days, w, h, bw),
  HStack({ width: w }, second(s.days.length ? sayDate(s.days[0].d, locale) : "", 13, { color: muted, ...LEFT }), Text("сегодня", { font: 13, color: CORAL })));
const again = side => Button({ action: "refresh" }, Icon("arrow-clockwise", { label: "Обновить", font: 17, color: "#F7F7F5B8", width: 32, height: 32, frameAlign: side }));
const row = (name, value, h, href) => Link(href, HStack({ spacing: 8, height: h, maxWidth: "infinity" }, t(name, 15, "semibold", { ...LEFT, lineLimit: 1 }), t(value, 15, "regular", { color: "#F7F7F5B8", monospacedDigit: true, fixedSize: true })));
const pagesList = (s, rh, corner = false, title = "Страницы сегодня") => s.pages.length
  ? List({ id: "pages", spacing: 0 }, Header({ height: 32, padding: { trailing: corner ? 32 : 0 } }, t(title, 17, "semibold", { ...LEFT, minScale: 0.8 })), s.pages.map(p => row(pageName(p.path), short(p.views), rh, "https://szkico.pl" + (p.path || "/"))))
  : VStack({ align: "leading", spacing: 4, ...FULL, frameAlign: "topLeading" }, t(title, 17, "semibold", { height: 32 }), second("Сегодня ещё никто не заходил", 15));
const sources = (s, n) => VStack({ align: "leading", spacing: 0, maxWidth: "infinity" }, t("Откуда пришли", 17, "semibold", { height: 32 }),
  s.sources.length ? s.sources.slice(0, n).map(x => HStack({ height: 28, maxWidth: "infinity" }, t(hostName(x.host), 15, "regular", LEFT), t(short(x.visits), 15, "regular", { color: "#F7F7F5B8", monospacedDigit: true }))) : second("Переходов сегодня не было", 15, { height: 28 }),
  ...Array.from({ length: Math.max(0, n - Math.max(1, Math.min(n, s.sources.length))) }, () => Spacer({ minLength: 28 })));
const quiet = s => s.lastHour + " за час · " + plural(s.views, "просмотр", "просмотра", "просмотров");

widget = {
  layout: 2,
  initialState: { updated: 0, visits: 0, views: 0, lastHour: 0, days: [], pages: [], sources: [] },
  refreshMinutes: 5,
  async load(ctx) {
    const r = await fetch(URL_STATS);
    if (!r.ok) throw new Error("HTTP " + r.status + " for stats: " + (await r.text()).slice(0, 200));
    const j = await r.json();
    if (!Array.isArray(j.days)) throw new Error("bad stats");
    Object.assign(ctx.state, { updated: j.updated || ctx.now, visits: j.visits || 0, views: j.views || 0, lastHour: j.lastHour || 0,
      days: j.days.slice(-14), pages: (j.pages || []).slice(0, 30), sources: (j.sources || []).slice(0, 5) });
  },
  leftOut: { small: ["refresh"] },
  actions: { async refresh(ctx) { await widget.load(ctx); } },
  render(ctx) {
    const s = ctx.state, f = ctx.family, cw = ctx.width - 40, ch = ctx.height - 40, col = { ...root, align: "leading", spacing: 0 };
    if (!s.updated) return VStack({ ...col, spacing: 8 }, t("szkico.pl", 17, "semibold"), Spacer({ minLength: 0 }), ruler(Array.from({ length: 14 }, () => ({ v: 0 })), cw, 24, 6), t(ctx.loadError ? "Нет связи" : "Загрузка…", 15, "regular", { color: "#F7F7F5B8" }));
    const big = String(s.visits);
    if (f === "small") return VStack(col, t("szkico.pl", 15, "semibold"), Spacer({ minLength: 8 }), hero("Люди сегодня", big, 34), Spacer({ minLength: 8 }), ruler(s.days, cw, 20, 5));
    if (f === "medium") return HStack({ ...root, align: "top", spacing: 16 },
      VStack({ align: "leading", spacing: 0, ...FULL, frameAlign: "topLeading" }, t("szkico.pl", 15, "semibold"), Spacer({ minLength: 8 }), hero("Люди сегодня", big, 34), second(s.lastHour + " за час", 15, { padding: { top: 6 } })),
      VStack({ align: "trailing", spacing: 0, width: 150, maxHeight: "infinity" }, again("topTrailing"), Spacer({ minLength: 4 }), ruler(s.days, 150, 80, 8)));
    const head = (corner = true) => HStack({ align: "top", spacing: 12, maxWidth: "infinity", height: 61 }, hero("szkico.pl · люди сегодня", big, 34), Spacer({ minLength: 0 }), corner ? again("topTrailing") : null);
    const line = second(quiet(s), 15, { padding: { top: 6 } });
    const chart = (w, h = 28) => VStack({ padding: { vertical: 12 } }, rulerBlock(s, w, h, 10, ctx.locale));
    const used = 61 + 24 + 12 + 48 + 12, rows = (avail, min) => { const n = Math.max(1, Math.floor((avail - 32) / min)); return (avail - 32) / n; };
    if (f === "large") return VStack(col, head(), line, chart(cw), pagesList(s, rows(ch - used, 32)));
    if (f === "extraWide") return HStack({ ...root, align: "top", spacing: 32 },
      VStack({ align: "leading", spacing: 0, ...FULL, frameAlign: "topLeading" }, head(false), line, chart((cw - 32) / 2, 40), sources(s, 4)),
      ZStack({ align: "topTrailing", ...FULL }, pagesList(s, rows(ch, 34), true), again("topTrailing")));
    const sh = 32 + 3 * 28 + 16;
    return VStack(col, head(), line, chart(cw), VStack({ padding: { bottom: 16 } }, sources(s, 3)), pagesList(s, rows(ch - used - sh, 36)));
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => VStack({ spacing: 0 }, Text("люди", { font: 13, color: "secondary" }), Text(String(ctx.state.visits), { font: 22, weight: "bold", lineLimit: 1, minScale: 0.6 })),
    rectangular: ctx => VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" }, Text("szkico.pl", { font: 15, weight: "semibold", lineLimit: 1 }),
      Text(ctx.state.updated ? plural(ctx.state.visits, "человек", "человека", "человек") + " сегодня" : "Загружаю…", { font: 15, lineLimit: 1 }),
      Text(ctx.state.updated ? ctx.state.lastHour + " за последний час" : "", { font: 15, color: "secondary", lineLimit: 1 })),
    inline: ctx => Text("szkico.pl: " + ctx.state.visits + " сегодня"),
  },
};
